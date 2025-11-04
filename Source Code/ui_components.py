# ui_components.py
# ROLE: Frontend Developer
# This module contains functions that create parts of the UI.

import streamlit as st

def render_sidebar():
    """
    Creates the sidebar content.
    """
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
        st.markdown("---")
        st.info("This modular app structure was designed to separate UI from model logic.")
