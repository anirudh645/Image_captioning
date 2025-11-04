# app.py
# ROLE: UI/UX Developer & Integrator
# This is the main file to run: `streamlit run app.py`

import streamlit as st
from PIL import Image

# Import the functions from our other modules
import model_handler
import ui_components
import auth

# ==============================================================================
# 1. Page Configuration (MUST be first!)
# ==============================================================================

st.set_page_config(
    page_title="AI Image Caption Generator",
    page_icon="📸",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==============================================================================
# 2. Initialize Session State
# ==============================================================================

if "authenticated" not in st.session_state:
    st.session_state.authenticated = False
    st.session_state.username = None
    st.session_state.model = None
    st.session_state.processor = None

# ==============================================================================
# 3. Authentication UI
# ==============================================================================

if not st.session_state.authenticated:
    st.title("🔐 Authentication")
    
    auth_tab1, auth_tab2 = st.tabs(["Login", "Register"])
    
    # --- Login Tab ---
    with auth_tab1:
        st.subheader("Login to Your Account")
        login_username = st.text_input("Username", key="login_username")
        login_password = st.text_input("Password", type="password", key="login_password")
        
        if st.button("Login", key="login_button"):
            if login_username and login_password:
                success, message = auth.login(login_username, login_password)
                if success:
                    st.session_state.authenticated = True
                    st.session_state.username = login_username
                    st.success(message)
                    # Load model and processor after successful login
                    with st.spinner("⏳ Loading AI model... This may take a moment on first login."):
                        st.session_state.model, st.session_state.processor = model_handler.load_model()
                    st.rerun()
                else:
                    st.error(message)
            else:
                st.warning("Please enter both username and password.")
    
    # --- Register Tab ---
    with auth_tab2:
        st.subheader("Create a New Account")
        register_username = st.text_input("Username", key="register_username")
        register_email = st.text_input("Email", key="register_email")
        register_password = st.text_input("Password", type="password", key="register_password")
        register_confirm_password = st.text_input(
            "Confirm Password", type="password", key="register_confirm_password"
        )
        
        if st.button("Register", key="register_button"):
            if register_username and register_email and register_password and register_confirm_password:
                if register_password != register_confirm_password:
                    st.error("Passwords do not match.")
                else:
                    success, message = auth.register(register_username, register_password, register_email)
                    if success:
                        st.success(message)
                    else:
                        st.error(message)
            else:
                st.warning("Please fill in all fields.")
    
    st.stop()

# ==============================================================================
# 4. Load Model & Render Sidebar
# ==============================================================================

# Render the sidebar UI
ui_components.render_sidebar()

# Get cached model and processor from session state
# If they don't exist (shouldn't happen after login, but just in case), load them
if st.session_state.model is None or st.session_state.processor is None:
    with st.spinner("⏳ Loading AI model... This may take a moment."):
        st.session_state.model, st.session_state.processor = model_handler.load_model()

model = st.session_state.model
processor = st.session_state.processor

# ==============================================================================
# 5. Main Page Content
# ==============================================================================

# Add logout button in sidebar
if st.sidebar.button("🚪 Logout"):
    st.session_state.authenticated = False
    st.session_state.username = None
    st.session_state.model = None
    st.session_state.processor = None
    st.rerun()

st.title("🖼️ AI Image Caption Generator")
st.markdown(
    f"Welcome, **{st.session_state.username}**! This tool leverages a powerful AI model to analyze and describe your images. "
    "Upload an image or provide a URL to see it in action."
)
st.markdown("---")

input_tab1, input_tab2 = st.tabs(["📁 Upload an Image", "🌐 Use an Image URL"])

# --- Tab 1: File Uploader ---
with input_tab1:
    uploaded_file = st.file_uploader(
        "Choose an image file...", type=["jpg", "jpeg", "png"]
    )
    
    if uploaded_file is not None:
        image = Image.open(uploaded_file).convert("RGB")
        
        st.subheader("Your Image")
        st.image(image, use_container_width=True)
        
        with st.spinner("🤖 Analyzing the image..."):
            # Use the model_handler functions
            caption = model_handler.get_caption(model, processor, image)
            st.subheader("✨ Generated Caption")
            st.success(caption)

# --- Tab 2: Image URL Input ---
with input_tab2:
    image_url = st.text_input(
        "Or enter an image URL here:", 
        "http://images.cocodataset.org/val2017/000000039769.jpg"
    )
    
    if st.button("Generate from URL", key="url_button"):
        if image_url:
            # Use the model_handler function
            image = model_handler.load_image_from_url(image_url)
            
            if image:
                st.subheader("Your Image")
                st.image(image, caption="Image from URL", use_container_width=True)
                
                with st.spinner("🤖 Analyzing the image..."):
                    # Use the model_handler functions
                    caption = model_handler.get_caption(model, processor, image)
                    st.subheader("✨ Generated Caption")
                    st.success(caption)
        else:
            st.warning("Please enter a URL.")
