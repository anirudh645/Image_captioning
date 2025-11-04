# model_handler.py
# ROLE: ML Inference Engineer
# This module handles loading the model and generating captions.

import streamlit as st
import torch
from transformers import BlipProcessor, BlipForConditionalGeneration
from PIL import Image
import requests

# --- Model Configuration ---
MODEL_ID = "Salesforce/blip-image-captioning-large"
DEVICE = torch.device("cuda" if torch.cuda.is_available() else "cpu")

# --- 1. Model Loading Function ---
@st.cache_resource
def load_model():
    """
    Loads and caches the BLIP model and processor.
    Moved from the main file to keep it organized.
    """
    print(f"Loading model '{MODEL_ID}' from Hugging Face...")
    model = BlipForConditionalGeneration.from_pretrained(MODEL_ID)
    processor = BlipProcessor.from_pretrained(MODEL_ID)
    
    model.to(DEVICE)
    print(f"Model loaded and moved to {DEVICE}")
    return model, processor

# --- 2. Caption Generation Function ---
def get_caption(model, processor, image):
    """
    Generates a caption for a given PIL image.
    """
    try:
        # Process the image
        inputs = processor(images=image, return_tensors="pt").to(DEVICE)

        # Generate caption IDs
        output_ids = model.generate(**inputs, max_length=50, num_beams=5) 

        # Decode the IDs into text
        caption = processor.decode(output_ids[0], skip_special_tokens=True)
        return caption
    except Exception as e:
        return f"Error generating caption: {e}"

# --- 3. Image Loading Function ---
def load_image_from_url(url):
    """
    Loads a PIL image from a web URL.
    Returns None if loading fails.
    """
    try:
        image = Image.open(requests.get(url, stream=True).raw).convert("RGB")
        return image
    except Exception as e:
        st.error(f"Could not load image. Please check the URL. Error: {e}")
        return None
