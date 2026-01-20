import streamlit as st
from PIL import Image
from rembg import remove
import numpy as np
import io
import torch
import traceback

# Page configuration
st.set_page_config(
    page_title="AI Background Remover",
    page_icon="🖼️",
    layout="wide"
)

# Determine device
DEVICE = 'cuda' if torch.cuda.is_available() else 'cpu'

def remove_background(image: Image.Image) -> Image.Image:
    """Remove background from image using rembg"""
    if image is None:
        return None

    try:
        # Ensure image is in a compatible format for rembg
        if image.mode != 'RGBA':
            image = image.convert('RGBA')

        # Convert PIL image to bytes (rembg input format)
        img_byte_arr = io.BytesIO()
        image.save(img_byte_arr, format='PNG')
        img_byte_arr = img_byte_arr.getvalue()

        # Remove background
        output_bytes = remove(img_byte_arr, device=DEVICE)

        # Convert back to PIL Image
        if output_bytes is not None:
            result_image = Image.open(io.BytesIO(output_bytes))
            return result_image
        else:
            return None

    except Exception as e:
        st.error(f"Error during background removal: {e}")
        st.error(traceback.format_exc())
        return None

# Main app
st.title("🖼️ AI Background Remover")
st.markdown("Upload an image to automatically remove the background using AI.")

# File uploader
uploaded_file = st.file_uploader(
    "Choose an image...",
    type=['png', 'jpg', 'jpeg'],
    help="Upload an image file (PNG, JPG, or JPEG)"
)

if uploaded_file is not None:
    # Display original image
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Original Image")
        original_image = Image.open(uploaded_file)
        st.image(original_image)
    
    with col2:
        st.subheader("Background Removed")
        
        # Process image
        with st.spinner("Removing background..."):
            result_image = remove_background(original_image)
        
        if result_image is not None:
            st.image(result_image)
            
            # Download button
            img_buffer = io.BytesIO()
            result_image.save(img_buffer, format='PNG')
            img_buffer.seek(0)
            
            st.download_button(
                label="Download Result",
                data=img_buffer,
                file_name="background_removed.png",
                mime="image/png"
            )
        else:
            st.error("Failed to remove background. Please try again.")
else:
    st.info("👆 Please upload an image to get started.")

# Footer
st.markdown("---")
st.markdown(f"**Device:** {DEVICE.upper()}")
