import os
import cv2
cv2.setNumThreads(0)
# ======= Imports =======
import streamlit as st
import shutil
from PIL import Image
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from streamlit_image_coordinates import streamlit_image_coordinates
from utils.sam_helper import load_sam, run_sam, overlay_masks_on_image, run_sam_click
from utils.resnet_helper import load_resnet50, preprocess_image, classify_image

def show_dashboard():
    
    st.markdown("""
    <style>
    .dashboard-title {
        font-size: 2rem;
        font-weight: 700;
        margin-bottom: 1.5rem;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        animation: fadeInDown 0.6s ease-out;
    }
    .info-card {
        background: rgba(255, 255, 255, 0.02);
        padding: 2rem;
        border-radius: 16px;
        margin-bottom: 2rem;
        border: 1px solid rgba(255, 255, 255, 0.05);
        border-left: 4px solid #667eea;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.1);
        backdrop-filter: blur(10px);
        transition: all 0.3s ease;
        animation: fadeInUp 0.6s ease-out;
    }
    .info-card:hover {
        transform: translateY(-3px);
        box-shadow: 0 8px 30px rgba(102, 126, 234, 0.2);
        border-left-color: #764ba2;
    }
    .info-card strong {
        color: #667eea;
        font-size: 1.1rem;
    }
    .info-card em {
        color: #888;
        font-size: 0.9rem;
    }
    @media (max-width: 768px) {
        .dashboard-title {
            font-size: 1.5rem;
        }
        .info-card {
            padding: 1.5rem;
        }
    }
    @media (max-width: 480px) {
        .dashboard-title {
            font-size: 1.3rem;
        }
        .info-card {
            padding: 1.2rem;
            font-size: 0.9rem;
        }
    }
    </style>
    <h1 class="dashboard-title">🌱 Plantation Monitoring (SAM Segmenter + RESNET50 Classification)</h1>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="info-card">
        <strong>📸 Upload Your Plantation Image</strong><br>
        Use Meta's <strong>Segment Anything Model (SAM)</strong> to segment plantation regions automatically or manually.
        <br><br>
        <em>⚡ Note: SAM runs faster on GPU. Expect slower performance on CPU.</em>
    </div>
    """, unsafe_allow_html=True)

    # -----------------------------------------------------
    # File Upload (Show first, load models later)
    # -----------------------------------------------------
    uploaded = st.file_uploader("📁 Choose an image file", type=["jpg", "jpeg", "png"])
    
    # Load ImageNet labels (lightweight, can load early)
    if os.path.exists("imagenet_classes.txt"):
        with open("imagenet_classes.txt") as f:
            imagenet_labels = [line.strip() for line in f.readlines()]
    else:
        imagenet_labels = [f"Class {i}" for i in range(1000)]
    
    # -----------------------------------------------------
    # Lazy Model Loading - Only when image is uploaded
    # -----------------------------------------------------
    def ensure_models_loaded():
        """Load models only when needed"""
        if "mask_generator" not in st.session_state:
            with st.spinner("🔄 Loading SAM model (please wait 20–60s)..."):
                st.session_state.mask_generator = load_sam()
            st.success("✅ SAM model loaded successfully!")
        
        if "resnet_model" not in st.session_state:
            with st.spinner("🧠 Loading ResNet50 model..."):
                st.session_state.resnet_model = load_resnet50()
            st.success("✅ ResNet50 model loaded successfully!")

    def resize_for_sam(img_np, max_dim=1024):
        h, w = img_np.shape[:2]
        if max(h, w) > max_dim:
            scale = max_dim / max(h, w)
            new_w, new_h = int(w * scale), int(h * scale)
            return cv2.resize(img_np, (new_w, new_h), interpolation=cv2.INTER_AREA)
        return img_np

    # -----------------------------------------------------
    # Mode Selection
    # -----------------------------------------------------
    if uploaded:
        image = Image.open(uploaded).convert("RGB")
        img_np = np.array(image)
        st.markdown("---")
        st.image(image, caption="Uploaded plantation image", width='stretch')

        mode = st.radio(
            "Select Segmentation Mode:",
            ["Automatic (Detect all regions)", "Manual (Click-based selection)"],
            horizontal=True
        )

        # -------------------------------------------------
        # Automatic Segmentation
        # -------------------------------------------------
        if mode == "Automatic (Detect all regions)":
            if st.button("🚀 Run SAM Segmentation"):
                # Load models if not already loaded
                ensure_models_loaded()
                
                with st.spinner("🔬 Running segmentation…"):
                    img_for_sam = resize_for_sam(img_np)
                    masks = run_sam(st.session_state.mask_generator, img_for_sam)

                if len(masks) == 0:
                    st.warning("⚠️ No masks detected — try another image.")
                else:
                    st.success(f"✅ Segmentation complete — {len(masks)} masks detected!")
                    overlay = overlay_masks_on_image(img_for_sam, masks, alpha=0.55)
                    st.image(overlay, caption="AI-generated segmentation overlay", width='stretch')

                    # Prepare output directory
                    output_dir = "output_segments"
                    if os.path.exists(output_dir):
                        shutil.rmtree(output_dir)
                    os.makedirs(output_dir, exist_ok=True)

                    results = []
                    st.markdown("### 💾 Saving & Classifying Segments…")
                    progress = st.progress(0)

                    for i, m in enumerate(masks):
                        seg = m["segmentation"]
                        ys, xs = np.where(seg)
                        if ys.size == 0 or xs.size == 0:
                            continue
                        y0, y1 = ys.min(), ys.max()
                        x0, x1 = xs.min(), xs.max()
                        crop = img_for_sam[y0:y1 + 1, x0:x1 + 1]

                        save_path = os.path.join(output_dir, f"segment_{i + 1}.png")
                        cv2.imwrite(save_path, cv2.cvtColor(crop, cv2.COLOR_RGB2BGR))

                        # Classify with ResNet50
                        img_t = preprocess_image(save_path)
                        label = classify_image(st.session_state.resnet_model, img_t, imagenet_labels)
                        results.append((f"Segment {i + 1}", label, save_path))

                        progress.progress((i + 1) / len(masks))

                    # ✅ Display results in grid with responsive layout
                    st.markdown("""
                    <style>
                    @media (max-width: 768px) {
                        [data-testid="column"] {
                            width: 100% !important;
                            margin-bottom: 1rem;
                        }
                    }
                    </style>
                    """, unsafe_allow_html=True)
                    st.markdown("### 🌿 Classified Segments")
                    cols = st.columns(3)
                    for idx, (name, label, path) in enumerate(results):
                        with cols[idx % 3]:
                            st.markdown(f"""
                            <div style='background: rgba(255, 255, 255, 0.02); 
                                        padding: 1rem; border-radius: 12px; margin-bottom: 1rem;
                                        border: 1px solid rgba(255, 255, 255, 0.05);
                                        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1);
                                        transition: all 0.3s ease;'
                                        onmouseover='this.style.transform="translateY(-3px)"; this.style.boxShadow="0 8px 25px rgba(102, 126, 234, 0.2)";'
                                        onmouseout='this.style.transform="translateY(0)"; this.style.boxShadow="0 4px 15px rgba(0, 0, 0, 0.1)";'>
                                <p style='color: #667eea; font-weight: 600; margin: 0 0 0.5rem 0; text-align: center;'>{name}: {label}</p>
                            </div>
                            """, unsafe_allow_html=True)
                            st.image(path, caption=f"{name}: {label}", width='stretch')

                    # 📊 Visualization
                    df = pd.DataFrame(results, columns=["Segment", "Label", "Path"])
                    fig, ax = plt.subplots(figsize=(7, 4))
                    df["Label"].value_counts().head(10).plot(kind="bar", color="#00ffff", ax=ax)
                    plt.title("Crop Type Distribution")
                    plt.xlabel("Crop Type")
                    plt.ylabel("Count")
                    st.pyplot(fig)

                    # 📥 CSV Download
                    csv = df[["Segment", "Label"]].to_csv(index=False).encode("utf-8")
                    st.download_button("📥 Download Classification Results", csv, "classification_results.csv", "text/csv")
                    st.success(f"✅ Classified {len(results)} segments successfully!")

        # -------------------------------------------------
        # Manual (Click-based) Segmentation
        # -------------------------------------------------
        else:
            st.markdown("### 🎯 Click on the image to select a region")
            click = streamlit_image_coordinates(image, key="click_image")

            if click is not None:
                x, y = int(click["x"]), int(click["y"])
                st.info(f"🖱️ Clicked at coordinates: (X={x}, Y={y})")

                if st.button("✂️ Segment Selected Object"):
                    # Load models if not already loaded (for click-based, we need SAM)
                    if "mask_generator" not in st.session_state:
                        with st.spinner("🔄 Loading SAM model for click-based segmentation..."):
                            st.session_state.mask_generator = load_sam()
                    
                    from utils.sam_helper import run_sam_click
                    with st.spinner("Running SAM click-based segmentation..."):
                        # run_sam_click will automatically use fine-tuned model if available
                        masks = run_sam_click(image_np=np.array(image), click_x=x, click_y=y)

                    if len(masks) > 0:
                        mask = masks[0]
                        mask_vis = np.array(image).copy()
                        color = np.array([0, 255, 0], dtype=np.uint8)
                        mask_vis[mask] = (mask_vis[mask] * 0.4 + color * 0.6).astype(np.uint8)
                        st.image(mask_vis, caption="Selected object segmented", width='stretch')
                        st.success("✅ Object segmented successfully!")
                    else:
                        st.warning("⚠️ No object detected at this point.")
            else:
                st.info("👆 Click anywhere on the image to start segmentation.")
    
    st.markdown("---")
    st.markdown("""
    <div style='text-align: center; padding: 2rem 1rem; margin-top: 3rem;
                border-top: 1px solid rgba(255, 255, 255, 0.1);'>
        <p style='color: #888; margin-bottom: 0.5rem; font-size: 0.95rem;'>Connect with us on social media</p>
        <p style='font-size: 1.8rem; margin: 1rem 0; transition: transform 0.3s;'>
            🌐 💼 📱 
        </p>
        <p style='color: #999; font-size: 0.85rem; margin-top: 1.5rem;'>
            © 2025 Plantation Monitoring System. All rights reserved.
        </p>
    </div>
    """, unsafe_allow_html=True)
