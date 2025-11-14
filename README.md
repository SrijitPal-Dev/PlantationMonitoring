# 🌱 Plantation Monitoring System

A modern, responsive web application for monitoring plantations using AI-powered image segmentation and classification.

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- Virtual environment (already set up)

### Running the Application

#### Option 1: Using the Virtual Environment (Recommended)

1. **Activate the virtual environment:**
   ```bash
   source venv/bin/activate
   ```

2. **Install dependencies (if not already installed):**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the Streamlit application:**
   ```bash
   streamlit run app.py
   ```

4. **Access the application:**
   - The app will automatically open in your default browser
   - Or manually navigate to: `http://localhost:8501`

#### Option 2: Direct Run (if dependencies are installed globally)

```bash
streamlit run app.py
```

### 📱 Features

- **Responsive Design**: Works seamlessly on desktop, tablet, and mobile devices
- **Modern UI**: Beautiful animations and hover effects
- **AI-Powered**: Uses Meta's SAM and ResNet50 for image segmentation and classification
- **User Authentication**: Secure login and signup system
- **Real-time Processing**: Upload and analyze plantation images instantly

### 🛠️ Troubleshooting

**If you encounter import errors:**
```bash
pip install --upgrade -r requirements.txt
```

**If Streamlit is not found:**
```bash
pip install streamlit
```

**To stop the application:**
- Press `Ctrl + C` in the terminal

### 📂 Project Structure

```
plantation-monitoring/
├── app.py              # Main application entry point
├── home.py             # Home page
├── dashboard.py        # Dashboard with image processing
├── about.py            # About page
├── contact.py          # Contact page
├── signup.py           # Login/Signup pages
├── database.py         # Database operations
├── models/             # AI model files
├── utils/              # Helper functions
└── requirements.txt    # Python dependencies
```

### 🌐 Browser Compatibility

- Chrome/Edge (Recommended)
- Firefox
- Safari
- Mobile browsers (iOS Safari, Chrome Mobile)

---

**Note**: The first time you run the application, SAM model loading may take 20-60 seconds. Subsequent runs will be faster as the model is cached in session state.

