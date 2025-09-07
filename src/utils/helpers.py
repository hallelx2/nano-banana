"""
Helper utilities for Nano Banana application
"""

import uuid
from datetime import datetime
from typing import Optional, Tuple, List
import streamlit as st
from PIL import Image
import io

def generate_unique_filename(prefix: str = "image", extension: str = ".png") -> str:
    """Generate unique filename with timestamp and UUID"""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    unique_id = str(uuid.uuid4())[:8]
    return f"{prefix}_{timestamp}_{unique_id}{extension}"

def resize_image_if_needed(image: Image.Image, max_size: int = 1024) -> Image.Image:
    """Resize image if it exceeds max_size while maintaining aspect ratio"""
    if max(image.size) <= max_size:
        return image
    
    # Calculate new size maintaining aspect ratio
    width, height = image.size
    if width > height:
        new_width = max_size
        new_height = int((height * max_size) / width)
    else:
        new_height = max_size
        new_width = int((width * max_size) / height)
    
    return image.resize((new_width, new_height), Image.Resampling.LANCZOS)

def image_to_bytes(image: Image.Image, format: str = "PNG") -> bytes:
    """Convert PIL Image to bytes"""
    img_byte_arr = io.BytesIO()
    image.save(img_byte_arr, format=format)
    return img_byte_arr.getvalue()

def bytes_to_image(image_bytes: bytes) -> Image.Image:
    """Convert bytes to PIL Image"""
    return Image.open(io.BytesIO(image_bytes))

def display_image_with_download(image: Image.Image, filename: str, caption: str = ""):
    """Display image in Streamlit with download button"""
    st.image(image, caption=caption, use_container_width=True)
    
    # Add download button
    img_bytes = image_to_bytes(image)
    st.download_button(
        label="📥 Download Image",
        data=img_bytes,
        file_name=filename,
        mime="image/png"
    )

def add_to_history(command: str, image_path: str) -> None:
    """Add command and result to session history"""
    if 'editing_history' not in st.session_state:
        st.session_state.editing_history = []
    
    st.session_state.editing_history.append({
        'timestamp': datetime.now(),
        'command': command,
        'image_path': image_path
    })
    
    # Keep only last 10 entries
    if len(st.session_state.editing_history) > 10:
        st.session_state.editing_history = st.session_state.editing_history[-10:]

def show_history_sidebar() -> None:
    """Display editing history in sidebar"""
    if 'editing_history' in st.session_state and st.session_state.editing_history:
        st.sidebar.markdown("### 📝 Recent Commands")
        for i, entry in enumerate(reversed(st.session_state.editing_history[-5:])):
            with st.sidebar.expander(f"{entry['timestamp'].strftime('%H:%M:%S')} - Command {len(st.session_state.editing_history)-i}"):
                st.write(entry['command'])
                if entry.get('image_path'):
                    try:
                        img = Image.open(entry['image_path'])
                        st.image(img, width=150)
                    except:
                        st.write("Image not available")

def validate_website_theme(theme: str) -> bool:
    """Validate if theme is appropriate for website use"""
    valid_themes = [
        "minimalist", "modern", "vintage", "professional", "creative",
        "corporate", "startup", "portfolio", "e-commerce", "blog",
        "restaurant", "travel", "technology", "healthcare", "education"
    ]
    return theme.lower() in valid_themes

def get_website_theme_suggestions() -> List[str]:
    """Get list of supported website themes"""
    return [
        "Minimalist", "Modern", "Vintage", "Professional", "Creative",
        "Corporate", "Startup", "Portfolio", "E-commerce", "Blog",
        "Restaurant", "Travel", "Technology", "Healthcare", "Education"
    ]