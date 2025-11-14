import streamlit as st

def show_home():
    
    # Hero Section with responsive design
    st.markdown("""
    <style>
    .hero-title {
        font-size: 2.5rem;
        font-weight: 700;
        margin-bottom: 1rem;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        animation: fadeInDown 0.8s ease-out;
    }
    @media (max-width: 768px) {
        .hero-title {
            font-size: 1.8rem;
        }
        .hero-card {
            padding: 1.5rem !important;
        }
        .hero-card h3 {
            font-size: 1.3rem !important;
        }
        .hero-card p {
            font-size: 0.9rem !important;
        }
    }
    @media (max-width: 480px) {
        .hero-title {
            font-size: 1.5rem;
        }
        .hero-card {
            padding: 1.2rem !important;
        }
    }
    </style>
    <h1 class="hero-title">🌱 Plantation Monitoring System</h1>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <div class='hero-card' style='background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                padding: 2.5rem; border-radius: 20px; margin-bottom: 2rem; text-align: center;
                box-shadow: 0 8px 30px rgba(102, 126, 234, 0.4);
                position: relative;
                overflow: hidden;
                animation: fadeInUp 0.8s ease-out;'>
        <div style='position: absolute; top: -50%; right: -50%; width: 200%; height: 200%; 
                    background: radial-gradient(circle, rgba(255,255,255,0.1) 0%, transparent 70%);
                    animation: pulse 4s ease-in-out infinite;'></div>
        <h3 style='color:white;margin:0;font-size:1.8rem;font-weight:600;position:relative;z-index:1;'>
            Smart Agriculture Powered by Artificial Intelligence
        </h3>
        <p style='color: rgba(255,255,255,0.95); margin-top: 1rem; font-size: 1.1rem; line-height: 1.7; position:relative;z-index:1;'>
            Upload drone or aerial images to automatically segment and classify crops using advanced AI models
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    # Quick Start Guide
    st.subheader("🚀 Quick Start Guide")
    
    st.markdown("""
    <style>
    .corner-login-signup {
        position: absolute;
        top: 0;
        right: 2.5rem;
        z-index: 9999;
        display: flex;
        gap: 0.5rem;
    }
    </style>
    <div class="corner-login-signup"></div>
    """, unsafe_allow_html=True)
    login_col, signup_col = st.columns([1,1])
    with login_col:
        if st.button("🔐 Login", key="corner_login_btn", use_container_width=True):
            st.session_state["page"] = "login"
            st.rerun()
    with signup_col:
        if st.button("✨ Sign Up", key="corner_signup_btn", use_container_width=True):
            st.session_state["page"] = "signup"
            st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)

    # Responsive columns - stack on mobile
    st.markdown("""
    <style>
    @media (max-width: 768px) {
        .step-card {
            margin-bottom: 1.5rem !important;
        }
    }
    </style>
    """, unsafe_allow_html=True)
    
    step_cols = st.columns(3)
    
    with step_cols[0]:
        st.markdown("""
        <div class='step-card' style='background: rgba(255, 255, 255, 0.02); 
                    padding: 1.5rem; border-radius: 16px; margin-bottom: 1rem;
                    border: 1px solid rgba(255, 255, 255, 0.05);
                    border-left: 4px solid #667eea;
                    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.1);
                    text-align: center;
                    transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
                    backdrop-filter: blur(10px);
                    animation: fadeInUp 0.6s ease-out 0.1s both;'
                    onmouseover='this.style.transform="translateY(-8px) scale(1.02)"; this.style.boxShadow="0 12px 35px rgba(102, 126, 234, 0.3)"; this.style.borderLeftColor="#764ba2";'
                    onmouseout='this.style.transform="translateY(0) scale(1)"; this.style.boxShadow="0 4px 20px rgba(0, 0, 0, 0.1)"; this.style.borderLeftColor="#667eea";'>
            <div style='font-size: 3.5rem; margin-bottom: 0.5rem; transition: transform 0.3s;'>📤</div>
            <h4 style='color: #667eea; margin: 0.5rem 0; font-weight: 600; font-size: 1.2rem;'>Step 1: Upload</h4>
            <p style='color: #ddd; margin: 0; font-size: 0.95rem; line-height: 1.6;'>
                Upload your drone or aerial plantation images in JPG, PNG, or JPEG format
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    with step_cols[1]:
        st.markdown("""
        <div class='step-card' style='background: rgba(255, 255, 255, 0.02); 
                    padding: 1.5rem; border-radius: 16px; margin-bottom: 1rem;
                    border: 1px solid rgba(255, 255, 255, 0.05);
                    border-left: 4px solid #667eea;
                    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.1);
                    text-align: center;
                    transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
                    backdrop-filter: blur(10px);
                    animation: fadeInUp 0.6s ease-out 0.2s both;'
                    onmouseover='this.style.transform="translateY(-8px) scale(1.02)"; this.style.boxShadow="0 12px 35px rgba(102, 126, 234, 0.3)"; this.style.borderLeftColor="#764ba2";'
                    onmouseout='this.style.transform="translateY(0) scale(1)"; this.style.boxShadow="0 4px 20px rgba(0, 0, 0, 0.1)"; this.style.borderLeftColor="#667eea";'>
            <div style='font-size: 3.5rem; margin-bottom: 0.5rem; transition: transform 0.3s;'>🔎</div>
            <h4 style='color: #667eea; margin: 0.5rem 0; font-weight: 600; font-size: 1.2rem;'>Step 2: Analyze</h4>
            <p style='color: #ddd; margin: 0; font-size: 0.95rem; line-height: 1.6;'>
                Our AI models automatically segment and identify individual crops in your images
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    with step_cols[2]:
        st.markdown("""
        <div class='step-card' style='background: rgba(255, 255, 255, 0.02); 
                    padding: 1.5rem; border-radius: 16px; margin-bottom: 1rem;
                    border: 1px solid rgba(255, 255, 255, 0.05);
                    border-left: 4px solid #667eea;
                    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.1);
                    text-align: center;
                    transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
                    backdrop-filter: blur(10px);
                    animation: fadeInUp 0.6s ease-out 0.3s both;'
                    onmouseover='this.style.transform="translateY(-8px) scale(1.02)"; this.style.boxShadow="0 12px 35px rgba(102, 126, 234, 0.3)"; this.style.borderLeftColor="#764ba2";'
                    onmouseout='this.style.transform="translateY(0) scale(1)"; this.style.boxShadow="0 4px 20px rgba(0, 0, 0, 0.1)"; this.style.borderLeftColor="#667eea";'>
            <div style='font-size: 3.5rem; margin-bottom: 0.5rem; transition: transform 0.3s;'>📊</div>
            <h4 style='color: #667eea; margin: 0.5rem 0; font-weight: 600; font-size: 1.2rem;'>Step 3: Review</h4>
            <p style='color: #ddd; margin: 0; font-size: 0.95rem; line-height: 1.6;'>
                Get detailed insights, classifications, and visualizations of your plantation data
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # What We Offer with responsive layout
    st.markdown("""
    <style>
    @media (max-width: 768px) {
        .feature-card {
            margin-bottom: 1.5rem !important;
        }
    }
    </style>
    """, unsafe_allow_html=True)
    
    st.subheader("💡 What We Offer")
    
    feature_col1, feature_col2 = st.columns(2)
    
    with feature_col1:
        st.markdown("""
        <div class='feature-card' style='background: rgba(255, 255, 255, 0.02); 
                    padding: 1.8rem; border-radius: 16px; margin-bottom: 1.5rem;
                    border: 1px solid rgba(255, 255, 255, 0.05);
                    border-left: 4px solid #667eea;
                    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.1);
                    transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
                    backdrop-filter: blur(10px);
                    animation: slideInLeft 0.6s ease-out 0.1s both;'
                    onmouseover='this.style.transform="translateX(8px) translateY(-3px)"; this.style.boxShadow="0 10px 30px rgba(102, 126, 234, 0.3)"; this.style.borderLeftColor="#764ba2";'
                    onmouseout='this.style.transform="translateX(0) translateY(0)"; this.style.boxShadow="0 4px 20px rgba(0, 0, 0, 0.1)"; this.style.borderLeftColor="#667eea";'>
            <h4 style='color: #667eea; margin-top: 0; font-weight: 600; font-size: 1.15rem; transition: color 0.3s;'>🎭 Advanced Image Segmentation</h4>
            <p style='color: #ddd; margin: 0; line-height: 1.7; font-size: 0.95rem;'>
                Powered by Meta's SAM (Segment Anything Model), we provide pixel-perfect 
                segmentation of individual plants, enabling precise monitoring and analysis 
                of each crop in your plantation.
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class='feature-card' style='background: rgba(255, 255, 255, 0.02); 
                    padding: 1.8rem; border-radius: 16px; margin-bottom: 1.5rem;
                    border: 1px solid rgba(255, 255, 255, 0.05);
                    border-left: 4px solid #764ba2;
                    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.1);
                    transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
                    backdrop-filter: blur(10px);
                    animation: slideInLeft 0.6s ease-out 0.2s both;'
                    onmouseover='this.style.transform="translateX(8px) translateY(-3px)"; this.style.boxShadow="0 10px 30px rgba(118, 75, 162, 0.3)"; this.style.borderLeftColor="#667eea";'
                    onmouseout='this.style.transform="translateX(0) translateY(0)"; this.style.boxShadow="0 4px 20px rgba(0, 0, 0, 0.1)"; this.style.borderLeftColor="#764ba2";'>
            <h4 style='color: #764ba2; margin-top: 0; font-weight: 600; font-size: 1.15rem; transition: color 0.3s;'>📈 Real-Time Monitoring</h4>
            <p style='color: #ddd; margin: 0; line-height: 1.7; font-size: 0.95rem;'>
                Track the health and growth of your plantation in real-time. Get instant 
                alerts and insights to make informed decisions quickly and efficiently.
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    with feature_col2:
        st.markdown("""
        <div class='feature-card' style='background: rgba(255, 255, 255, 0.02); 
                    padding: 1.8rem; border-radius: 16px; margin-bottom: 1.5rem;
                    border: 1px solid rgba(255, 255, 255, 0.05);
                    border-left: 4px solid #667eea;
                    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.1);
                    transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
                    backdrop-filter: blur(10px);
                    animation: slideInLeft 0.6s ease-out 0.3s both;'
                    onmouseover='this.style.transform="translateX(8px) translateY(-3px)"; this.style.boxShadow="0 10px 30px rgba(102, 126, 234, 0.3)"; this.style.borderLeftColor="#764ba2";'
                    onmouseout='this.style.transform="translateX(0) translateY(0)"; this.style.boxShadow="0 4px 20px rgba(0, 0, 0, 0.1)"; this.style.borderLeftColor="#667eea";'>
            <h4 style='color: #667eea; margin-top: 0; font-weight: 600; font-size: 1.15rem; transition: color 0.3s;'>🧠 Smart Crop Classification</h4>
            <p style='color: #ddd; margin: 0; line-height: 1.7; font-size: 0.95rem;'>
                Using ResNet50 deep learning architecture, our system accurately identifies 
                and classifies multiple crop types, helping you maintain organized and 
                efficient plantation records.
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class='feature-card' style='background: rgba(255, 255, 255, 0.02); 
                    padding: 1.8rem; border-radius: 16px; margin-bottom: 1.5rem;
                    border: 1px solid rgba(255, 255, 255, 0.05);
                    border-left: 4px solid #764ba2;
                    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.1);
                    transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
                    backdrop-filter: blur(10px);
                    animation: slideInLeft 0.6s ease-out 0.4s both;'
                    onmouseover='this.style.transform="translateX(8px) translateY(-3px)"; this.style.boxShadow="0 10px 30px rgba(118, 75, 162, 0.3)"; this.style.borderLeftColor="#667eea";'
                    onmouseout='this.style.transform="translateX(0) translateY(0)"; this.style.boxShadow="0 4px 20px rgba(0, 0, 0, 0.1)"; this.style.borderLeftColor="#764ba2";'>
            <h4 style='color: #764ba2; margin-top: 0; font-weight: 600; font-size: 1.15rem; transition: color 0.3s;'>🌍 Scalable Solution</h4>
            <p style='color: #ddd; margin: 0; line-height: 1.7; font-size: 0.95rem;'>
                From small farms to large-scale plantations, our system scales to meet 
                your needs. Process thousands of images efficiently with consistent accuracy.
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Technology Highlights
    st.subheader("⚡ Powered By Cutting-Edge AI")
    
    tech_cols = st.columns(2)
    
    with tech_cols[0]:
        st.markdown("""
        <div style='background: rgba(255, 255, 255, 0.02); 
                    padding: 2rem; border-radius: 12px; text-align: center;
                    border: 1px solid rgba(255, 255, 255, 0.05);
                    box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1);
                    transition: transform 0.3s ease;'
                    onmouseover='this.style.transform="scale(1.02)"; this.style.boxShadow="0 8px 25px rgba(102, 126, 234, 0.2)";'
                    onmouseout='this.style.transform="scale(1)"; this.style.boxShadow="0 4px 15px rgba(0, 0, 0, 0.1)";'>
            <div style='font-size: 3rem; margin-bottom: 1rem;'>🎭</div>
            <h3 style='color: #667eea; margin: 0.5rem 0; font-weight: 600;'>Meta's SAM</h3>
            <p style='color: #ddd; margin: 0; line-height: 1.6;'>
                Segment Anything Model for precise boundary detection and plant identification
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    with tech_cols[1]:
        st.markdown("""
        <div style='background: rgba(255, 255, 255, 0.02); 
                    padding: 2rem; border-radius: 12px; text-align: center;
                    border: 1px solid rgba(255, 255, 255, 0.05);
                    box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1);
                    transition: transform 0.3s ease;'
                    onmouseover='this.style.transform="scale(1.02)"; this.style.boxShadow="0 8px 25px rgba(118, 75, 162, 0.2)";'
                    onmouseout='this.style.transform="scale(1)"; this.style.boxShadow="0 4px 15px rgba(0, 0, 0, 0.1)";'>
            <div style='font-size: 3rem; margin-bottom: 1rem;'>🧠</div>
            <h3 style='color: #764ba2; margin: 0.5rem 0; font-weight: 600;'>ResNet50</h3>
            <p style='color: #ddd; margin: 0; line-height: 1.6;'>
                Deep residual learning for robust crop classification and identification
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Benefits Section
    st.subheader("🌟 Why Choose Our System?")
    
    # Responsive benefit columns - 4 on desktop, 2 on tablet, 1 on mobile
    st.markdown("""
    <style>
    @media (max-width: 768px) {
        .benefit-card {
            margin-bottom: 1rem !important;
        }
    }
    </style>
    """, unsafe_allow_html=True)
    
    benefit_cols = st.columns(4)
    
    with benefit_cols[0]:
        st.markdown("""
        <div class='benefit-card' style='background: rgba(255, 255, 255, 0.02); 
                    padding: 1.8rem; border-radius: 16px; text-align: center;
                    border: 1px solid rgba(255, 255, 255, 0.05);
                    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.1);
                    transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
                    backdrop-filter: blur(10px);
                    animation: fadeInUp 0.6s ease-out 0.1s both;'
                    onmouseover='this.style.transform="translateY(-8px) scale(1.05)"; this.style.boxShadow="0 12px 35px rgba(102, 126, 234, 0.3)";'
                    onmouseout='this.style.transform="translateY(0) scale(1)"; this.style.boxShadow="0 4px 20px rgba(0, 0, 0, 0.1)";'>
            <div style='font-size: 3rem; margin-bottom: 0.8rem; transition: transform 0.3s;'>⚡</div>
            <h4 style='color: #667eea; margin: 0.5rem 0; font-weight: 600; font-size: 1.1rem;'>Fast</h4>
            <p style='color: #ddd; margin: 0; font-size: 0.9rem; line-height: 1.5;'>
                Quick processing and instant results
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    with benefit_cols[1]:
        st.markdown("""
        <div class='benefit-card' style='background: rgba(255, 255, 255, 0.02); 
                    padding: 1.8rem; border-radius: 16px; text-align: center;
                    border: 1px solid rgba(255, 255, 255, 0.05);
                    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.1);
                    transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
                    backdrop-filter: blur(10px);
                    animation: fadeInUp 0.6s ease-out 0.2s both;'
                    onmouseover='this.style.transform="translateY(-8px) scale(1.05)"; this.style.boxShadow="0 12px 35px rgba(102, 126, 234, 0.3)";'
                    onmouseout='this.style.transform="translateY(0) scale(1)"; this.style.boxShadow="0 4px 20px rgba(0, 0, 0, 0.1)";'>
            <div style='font-size: 3rem; margin-bottom: 0.8rem; transition: transform 0.3s;'>🎯</div>
            <h4 style='color: #667eea; margin: 0.5rem 0; font-weight: 600; font-size: 1.1rem;'>Accurate</h4>
            <p style='color: #ddd; margin: 0; font-size: 0.9rem; line-height: 1.5;'>
                95%+ accuracy in crop identification
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    with benefit_cols[2]:
        st.markdown("""
        <div class='benefit-card' style='background: rgba(255, 255, 255, 0.02); 
                    padding: 1.8rem; border-radius: 16px; text-align: center;
                    border: 1px solid rgba(255, 255, 255, 0.05);
                    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.1);
                    transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
                    backdrop-filter: blur(10px);
                    animation: fadeInUp 0.6s ease-out 0.3s both;'
                    onmouseover='this.style.transform="translateY(-8px) scale(1.05)"; this.style.boxShadow="0 12px 35px rgba(102, 126, 234, 0.3)";'
                    onmouseout='this.style.transform="translateY(0) scale(1)"; this.style.boxShadow="0 4px 20px rgba(0, 0, 0, 0.1)";'>
            <div style='font-size: 3rem; margin-bottom: 0.8rem; transition: transform 0.3s;'>🔒</div>
            <h4 style='color: #667eea; margin: 0.5rem 0; font-weight: 600; font-size: 1.1rem;'>Secure</h4>
            <p style='color: #ddd; margin: 0; font-size: 0.9rem; line-height: 1.5;'>
                Your data is safe and private
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    with benefit_cols[3]:
        st.markdown("""
        <div class='benefit-card' style='background: rgba(255, 255, 255, 0.02); 
                    padding: 1.8rem; border-radius: 16px; text-align: center;
                    border: 1px solid rgba(255, 255, 255, 0.05);
                    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.1);
                    transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
                    backdrop-filter: blur(10px);
                    animation: fadeInUp 0.6s ease-out 0.4s both;'
                    onmouseover='this.style.transform="translateY(-8px) scale(1.05)"; this.style.boxShadow="0 12px 35px rgba(102, 126, 234, 0.3)";'
                    onmouseout='this.style.transform="translateY(0) scale(1)"; this.style.boxShadow="0 4px 20px rgba(0, 0, 0, 0.1)";'>
            <div style='font-size: 3rem; margin-bottom: 0.8rem; transition: transform 0.3s;'>💰</div>
            <h4 style='color: #667eea; margin: 0.5rem 0; font-weight: 600; font-size: 1.1rem;'>Cost-Effective</h4>
            <p style='color: #ddd; margin: 0; font-size: 0.9rem; line-height: 1.5;'>
                Reduce manual monitoring costs
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Call to Action
    st.markdown("""
    <div style='background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                padding: 2.5rem; border-radius: 12px; text-align: center;
                box-shadow: 0 6px 20px rgba(102, 126, 234, 0.3);'>
        <h3 style='color: white; margin-top: 0; font-weight: 600;'>🚀 Ready to Get Started?</h3>
        <p style='color: rgba(255,255,255,0.95); margin-bottom: 1rem; font-size: 1.1rem; line-height: 1.6;'>
            Navigate to the <strong>Dashboard</strong> page to upload your plantation images
            and experience the power of AI-driven crop monitoring!
        </p>
        <p style='color: rgba(255,255,255,0.9); margin: 0; font-size: 0.95rem;'>
            ⬅️ Use the sidebar to explore all features
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)

    # Footer
    st.markdown("""
    <div style='margin-top: 3rem; padding-top: 2rem; 
                border-top: 1px solid rgba(255, 255, 255, 0.1);'>
        <div style='text-align: center;'>
            <p style='color: #888; margin-bottom: 0.5rem; font-size: 0.9rem;'>Connect with us on social media</p>
            <p style='font-size: 1.5rem; margin: 1rem 0;'>
                🌐 💼 📱 
            </p>
            <p style='color: #888; font-size: 0.85rem; margin-top: 1.5rem;'>
                © 2025 Plantation Monitoring System. All rights reserved.
            </p>
        </div>
    </div>
    """, unsafe_allow_html=True)