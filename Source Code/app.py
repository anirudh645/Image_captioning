# app.py
# ROLE: UI/UX Developer & Integrator
# This is the main file to run: `streamlit run app.py`

import streamlit as st
from PIL import Image

# Import the functions from our other modules
import model_handler
import ui_components

# ==============================================================================
# 1. Page Configuration
# ==============================================================================

st.set_page_config(
    page_title="AI Image Caption Generator",
    page_icon="📸",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==============================================================================
# 2. Load Model & Render Sidebar
# ==============================================================================

# Load the "brain" (model and processor)
model, processor = model_handler.load_model()

# Render the sidebar UI
ui_components.render_sidebar()

# ==============================================================================
# 3. Main Page Content
# ==============================================================================

st.title("🖼️ AI Image Caption Generator")
st.markdown(
    "Welcome! This tool leverages a powerful AI model to analyze and describe your images. "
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
        st.image(image, use_column_width=True)
        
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
                st.image(image, caption="Image from URL", use_column_width=True)
                
                with st.spinner("🤖 Analyzing the image..."):
                    # Use the model_handler functions
                    caption = model_handler.get_caption(model, processor, image)
                    st.subheader("✨ Generated Caption")
                    st.success(caption)
        else:
            st.warning("Please enter a URL.")
