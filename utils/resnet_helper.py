# utils/resnet_helper.py
# Lazy imports - only import heavy libraries when needed
import os
from PIL import Image
import warnings
warnings.filterwarnings("ignore", category=UserWarning)

# Heavy imports moved inside functions to avoid slow startup
# import torch
# import torch.nn as nn
# from torchvision import models, transforms


# ✅ Preprocessing transform for ResNet50 (lazy initialization)
def get_preprocess():
    """Get preprocessing transform, importing torchvision only when needed"""
    from torchvision import transforms
    return transforms.Compose([
        transforms.Resize((224, 224)),
        transforms.ToTensor(),
        transforms.Normalize(
            mean=[0.485, 0.456, 0.406],
            std=[0.229, 0.224, 0.225]
        )
    ])

# ✅ Load fine-tuned ResNet50 (prefers fine-tuned, falls back to base)
def load_resnet50():
    """
    Loads fine-tuned ResNet50 model if available, otherwise falls back to base model.
    """
    # Lazy import heavy dependencies
    import torch
    from torchvision import models
    
    fine_tuned_path = "models/best_resnet50.pth"
    base_model_path = "models/resnet50_imagenet.pth"
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    os.makedirs("models", exist_ok=True)

    # Initialize model architecture
    model = models.resnet50(weights=None)
    
    # Try to load fine-tuned model first
    if os.path.exists(fine_tuned_path):
        try:
            print("🔄 Loading fine-tuned ResNet50 model...")
            checkpoint = torch.load(fine_tuned_path, map_location=device)
            
            # Handle different checkpoint formats
            if isinstance(checkpoint, dict):
                if 'model_state_dict' in checkpoint:
                    model.load_state_dict(checkpoint['model_state_dict'], strict=False)
                elif 'state_dict' in checkpoint:
                    model.load_state_dict(checkpoint['state_dict'], strict=False)
                elif 'model' in checkpoint:
                    model.load_state_dict(checkpoint['model'], strict=False)
                else:
                    # Try loading the entire dict as state_dict
                    model.load_state_dict(checkpoint, strict=False)
            else:
                model.load_state_dict(checkpoint, strict=False)
            
            print("✅ Fine-tuned ResNet50 loaded successfully!")
        except Exception as e:
            print(f"⚠️ Error loading fine-tuned model: {e}")
            print("🔄 Falling back to base model...")
            # Fall through to load base model
            if os.path.exists(base_model_path):
                try:
                    model.load_state_dict(torch.load(base_model_path, map_location=device))
                    print("✅ Loaded base ResNet50 from local weights.")
                except:
                    # Download and use pretrained weights
                    pretrained = models.resnet50(weights=models.ResNet50_Weights.IMAGENET1K_V1)
                    torch.save(pretrained.state_dict(), base_model_path)
                    model.load_state_dict(pretrained.state_dict())
                    print("📥 Downloaded and saved pretrained ResNet50 weights.")
            else:
                # Download and save pretrained weights
                pretrained = models.resnet50(weights=models.ResNet50_Weights.IMAGENET1K_V1)
                torch.save(pretrained.state_dict(), base_model_path)
                model.load_state_dict(pretrained.state_dict())
                print("📥 Downloaded and saved pretrained ResNet50 weights.")
    else:
        # Load base model
        print("🔄 Fine-tuned model not found, loading base ResNet50...")
        if os.path.exists(base_model_path):
            try:
                model.load_state_dict(torch.load(base_model_path, map_location=device))
                print("✅ Loaded base ResNet50 from local weights.")
            except Exception as e:
                print(f"⚠️ Error loading base weights: {e}")
                # Download and use pretrained weights
                pretrained = models.resnet50(weights=models.ResNet50_Weights.IMAGENET1K_V1)
                torch.save(pretrained.state_dict(), base_model_path)
                model.load_state_dict(pretrained.state_dict())
                print("📥 Downloaded and saved pretrained ResNet50 weights.")
        else:
            # Download and save pretrained weights
            import urllib.request
            url = "https://download.pytorch.org/models/resnet50-0676ba61.pth"
            print("⬇️ Downloading ResNet50 weights...")
            try:
                urllib.request.urlretrieve(url, base_model_path)
                model.load_state_dict(torch.load(base_model_path, map_location=device))
                print("✅ Loaded downloaded ResNet50 weights.")
            except Exception as e:
                print(f"⚠️ Download failed: {e}, using torchvision pretrained weights...")
                pretrained = models.resnet50(weights=models.ResNet50_Weights.IMAGENET1K_V1)
                torch.save(pretrained.state_dict(), base_model_path)
                model.load_state_dict(pretrained.state_dict())
                print("📥 Saved pretrained ResNet50 weights.")

    model.eval().to(device)
    return model


# ✅ Convert image to tensor
def preprocess_image(image_path):
    image = Image.open(image_path).convert("RGB")
    preprocess = get_preprocess()  # Get transform when needed
    img_t = preprocess(image).unsqueeze(0)
    return img_t


# ✅ Run classification on single image
def classify_image(model, img_t, labels=None):
    import torch  # Lazy import
    device = next(model.parameters()).device
    with torch.no_grad():
        outputs = model(img_t.to(device))
        _, predicted = outputs.max(1)

    pred_idx = predicted.item()
    if labels and 0 <= pred_idx < len(labels):
        return labels[pred_idx]
    else:
        return f"Class {pred_idx}"
