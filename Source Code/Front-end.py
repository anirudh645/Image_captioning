import streamlit as st
from PIL import Image
import requests

# --- NEW IMPORTS ---
import torch
# We now import the BLIP model and processor
from transformers import BlipProcessor, BlipForConditionalGeneration 
# ---------------------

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
# 2. Sidebar Content
# ==============================================================================

with st.sidebar:
    st.header("About the Project")
    st.markdown("""
        This application demonstrates an advanced AI model that automatically generates descriptive captions for images. It bridges the gap between visual content and textual understanding.
        
        **Technology Stack:**
        - **Model:** BLIP (Salesforce/blip-image-captioning-large)
        - **Framework:** Streamlit, Hugging Face Transformers
    """)
    st.markdown("---")
    st.header("How to Use")
    st.markdown("""
        1. **Choose an input method** in the main panel (Upload or URL).
        2. **Provide your image** using the selected option.
        3. **View the result!** The generated caption will appear below your image.
    """)

# ==============================================================================
# 3. NEW: Model Loading (Using BLIP)
# ==============================================================================

# --- DEFINE MODEL ID ---
# This is the new, more accurate model we will use.
MODEL_ID = "Salesforce/blip-image-captioning-large" 

# --- SET DEVICE (GPU or CPU) ---
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

# --- CACHED FUNCTION TO LOAD MODEL ---
# This function will now download and cache the BLIP model.
@st.cache_resource
def load_model():
    print(f"Loading model '{MODEL_ID}' from Hugging Face...")
    # This will download the model to your cache on the first run.
    model = BlipForConditionalGeneration.from_pretrained(MODEL_ID)
    processor = BlipProcessor.from_pretrained(MODEL_ID)
    
    model.to(device) # Move model to GPU if available
    print(f"Model loaded and moved to {device}")
    return model, processor

# --- LOAD THE MODEL (this will call the cached function) ---
# We now get a 'processor' which handles both images and text
model, processor = load_model()


# --- UPDATED FUNCTION TO GENERATE CAPTION ---
def get_caption(image):
    try:
        # 1. Process the image
        # The BLIP processor handles everything for us
        inputs = processor(images=image, return_tensors="pt").to(device)

        # 2. Generate caption IDs
        # We can use beam search (num_beams) for better results!
        output_ids = model.generate(**inputs, max_length=50, num_beams=5) 

        # 3. Decode the IDs into text
        caption = processor.decode(output_ids[0], skip_special_tokens=True)
        return caption
    except Exception as e:
        return f"Error generating caption: {e}"

# ==============================================================================
# 4. Main Page Content (No changes needed here)
# ==============================================================================

# Main title of the app
st.title("🖼️ AI Image Caption Generator")

st.markdown(
    "Welcome! This tool leverages a powerful AI model to analyze and describe your images in human-like language. "
    "Upload an image or provide a URL to see it in action."
)
st.markdown("---")

# Use tabs for a clean layout to separate the two input methods
input_tab1, input_tab2 = st.tabs(["📁 Upload an Image", "🌐 Use an Image URL"])

# --- Tab 1: File Uploader ---
with input_tab1:
    uploaded_file = st.file_uploader(
        "Choose an image file from your computer...", type=["jpg", "jpeg", "png"]
    )
    
    if uploaded_file is not None:
        image = Image.open(uploaded_file).convert("RGB")
        
        st.subheader("Your Image")
        st.image(image, use_column_width=True)
        
        with st.spinner("🤖 Analyzing the image..."):
            caption = get_caption(image)
            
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
            try:
                image = Image.open(requests.get(image_url, stream=True).raw).convert("RGB")
                
                st.subheader("Your Image")
                st.image(image, caption="Image from URL", use_column_width=True)
                
                with st.spinner("🤖 Analyzing the image..."):
                    caption = get_caption(image)
                    
                    st.subheader("✨ Generated Caption")
                    st.success(caption)
            except Exception as e:
                st.error(f"Could not load image. Please check the URL. Error: {e}")
        else:
            st.warning("Please enter a URL.")

# ==============================================================================
# 5. Footer
# ==============================================================================
# st.markdown("---")
# st.markdown("Developed by Anirudh | [anirudh.engineer](http://anirudh.engineer)")