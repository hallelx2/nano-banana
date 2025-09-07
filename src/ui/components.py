"""
Reusable UI components for Nano Banana application
"""

import io
from typing import Any, Dict, List, Optional

import streamlit as st
from PIL import Image

from ..ai.prompt_engineering import ImageCategory, WebsiteTheme
from ..utils.helpers import (display_image_with_download,
                             generate_unique_filename)


class ThemeSelector:
    """Website theme selection component"""

    @staticmethod
    def render(key: str = "theme_selector") -> WebsiteTheme:
        """
        Render theme selection UI

        Args:
            key: Unique key for the component

        Returns:
            Selected WebsiteTheme
        """
        st.markdown("### 🎨 Website Theme")

        theme_options = {
            "Modern": WebsiteTheme.MODERN,
            "Minimalist": WebsiteTheme.MINIMALIST,
            "Professional": WebsiteTheme.PROFESSIONAL,
            "Creative": WebsiteTheme.CREATIVE,
            "Vintage": WebsiteTheme.VINTAGE,
            "Corporate": WebsiteTheme.CORPORATE,
            "Startup": WebsiteTheme.STARTUP,
            "E-commerce": WebsiteTheme.ECOMMERCE,
            "Portfolio": WebsiteTheme.PORTFOLIO,
            "Restaurant": WebsiteTheme.RESTAURANT,
            "Technology": WebsiteTheme.TECHNOLOGY,
            "Healthcare": WebsiteTheme.HEALTHCARE,
            "Education": WebsiteTheme.EDUCATION,
        }

        selected_theme_name = st.selectbox(
            "Choose your website theme:",
            options=list(theme_options.keys()),
            index=0,
            key=key,
            help="This will influence the style and mood of generated images",
        )

        return theme_options[selected_theme_name]


class CategorySelector:
    """Image category selection component"""

    @staticmethod
    def render(key: str = "category_selector") -> ImageCategory:
        """
        Render category selection UI

        Args:
            key: Unique key for the component

        Returns:
            Selected ImageCategory
        """
        st.markdown("### 📂 Image Category")

        category_options = {
            "Hero Image": ImageCategory.HERO,
            "Product Showcase": ImageCategory.PRODUCT_SHOWCASE,
            "Background Element": ImageCategory.BACKGROUND,
            "Content Support": ImageCategory.CONTENT_SUPPORT,
            "Logo/Branding": ImageCategory.LOGO_BRANDING,
            "Testimonial": ImageCategory.TESTIMONIAL,
            "Team Photo": ImageCategory.TEAM_PHOTO,
            "Gallery Image": ImageCategory.GALLERY,
        }

        selected_category_name = st.selectbox(
            "What type of image do you need?",
            options=list(category_options.keys()),
            index=3,  # Default to Content Support
            key=key,
            help="This helps optimize the image for its intended use on your website",
        )

        return category_options[selected_category_name]


class ImageUploader:
    """Image upload and management component"""

    @staticmethod
    def render(
        key: str = "image_uploader", multiple: bool = True, max_files: int = 3
    ) -> List[Image.Image]:
        """
        Render image upload UI

        Args:
            key: Unique key for the component
            multiple: Allow multiple file uploads
            max_files: Maximum number of files (for composition)

        Returns:
            List of uploaded PIL Images
        """
        st.markdown("### 📤 Upload Images")

        if multiple:
            st.info(f"Upload up to {max_files} images for composition or editing")
        else:
            st.info("Upload an image to edit")

        uploaded_files = st.file_uploader(
            "Choose image files",
            type=["png", "jpg", "jpeg", "webp"],
            accept_multiple_files=multiple,
            key=key,
        )

        images = []

        if uploaded_files:
            files_to_process = uploaded_files if multiple else [uploaded_files]

            if len(files_to_process) > max_files:
                st.warning(f"⚠️ Only the first {max_files} images will be used")
                files_to_process = files_to_process[:max_files]

            for i, uploaded_file in enumerate(files_to_process):
                try:
                    image = Image.open(uploaded_file)
                    images.append(image)

                    # Show thumbnail
                    with st.expander(f"📷 {uploaded_file.name}"):
                        col1, col2 = st.columns([1, 2])
                        with col1:
                            st.image(image, width=150)
                        with col2:
                            st.write(f"**Size:** {image.size[0]} x {image.size[1]}")
                            st.write(f"**Format:** {image.format}")
                            st.write(f"**Mode:** {image.mode}")

                except Exception as e:
                    st.error(f"❌ Error loading {uploaded_file.name}: {str(e)}")

        return images


class ImageEditor:
    """Image editing interface component"""

    @staticmethod
    def render(
        current_image: Optional[Image.Image] = None, key: str = "image_editor"
    ) -> Dict[str, Any]:
        """
        Render image editing interface

        Args:
            current_image: Currently selected image for editing
            key: Unique key for the component

        Returns:
            Dictionary with editing parameters and commands
        """
        st.markdown("### ✏️ Image Editor")

        if not current_image:
            st.info("Upload an image to start editing")
            return {}

        # Display current image
        st.image(current_image, caption="Current Image", use_container_width=True)

        # Editing options
        editing_mode = st.radio(
            "Editing Mode:",
            ["Quick Edits", "Advanced Editing", "Style Transfer"],
            key=f"{key}_mode",
        )

        edit_params = {}

        if editing_mode == "Quick Edits":
            edit_params = ImageEditor._render_quick_edits(key)
        elif editing_mode == "Advanced Editing":
            edit_params = ImageEditor._render_advanced_editing(key)
        else:  # Style Transfer
            edit_params = ImageEditor._render_style_transfer(key)

        edit_params["mode"] = editing_mode
        return edit_params

    @staticmethod
    def _render_quick_edits(key: str) -> Dict[str, Any]:
        """Render quick editing options"""
        st.markdown("#### Quick Adjustments")

        col1, col2 = st.columns(2)

        with col1:
            brightness = st.slider("Brightness", -50, 50, 0, key=f"{key}_brightness")
            contrast = st.slider("Contrast", -50, 50, 0, key=f"{key}_contrast")
            saturation = st.slider("Saturation", -50, 50, 0, key=f"{key}_saturation")

        with col2:
            warmth = st.slider("Warmth", -50, 50, 0, key=f"{key}_warmth")
            sharpness = st.slider("Sharpness", -50, 50, 0, key=f"{key}_sharpness")
            vignette = st.slider("Vignette", 0, 100, 0, key=f"{key}_vignette")

        return {
            "brightness": brightness,
            "contrast": contrast,
            "saturation": saturation,
            "warmth": warmth,
            "sharpness": sharpness,
            "vignette": vignette,
        }

    @staticmethod
    def _render_advanced_editing(key: str) -> Dict[str, Any]:
        """Render advanced editing options"""
        st.markdown("#### Advanced Editing")

        edit_instruction = st.text_area(
            "Describe your edit:",
            placeholder="e.g., 'Change the background to a sunset', 'Add dramatic lighting', 'Make it more colorful'",
            key=f"{key}_instruction",
        )

        col1, col2 = st.columns(2)

        with col1:
            preserve_subject = st.checkbox(
                "Preserve main subject", True, key=f"{key}_preserve"
            )
            maintain_composition = st.checkbox(
                "Maintain composition", True, key=f"{key}_composition"
            )

        with col2:
            quality_level = st.select_slider(
                "Quality Level",
                ["Standard", "High", "Ultra"],
                "High",
                key=f"{key}_quality",
            )

        return {
            "edit_instruction": edit_instruction,
            "preserve_subject": preserve_subject,
            "maintain_composition": maintain_composition,
            "quality_level": quality_level,
        }

    @staticmethod
    def _render_style_transfer(key: str) -> Dict[str, Any]:
        """Render style transfer options"""
        st.markdown("#### Style Transfer")

        target_theme = ThemeSelector.render(f"{key}_target_theme")

        preserve_structure = st.checkbox(
            "Preserve original structure", True, key=f"{key}_preserve_structure"
        )

        intensity = st.slider(
            "Style Transfer Intensity", 0, 100, 75, key=f"{key}_intensity"
        )

        return {
            "target_theme": target_theme,
            "preserve_structure": preserve_structure,
            "intensity": intensity,
        }


class ImageGallery:
    """Image gallery component for displaying results"""

    @staticmethod
    def render(images: List[Dict[str, Any]], key: str = "gallery") -> Optional[int]:
        """
        Render image gallery with selection

        Args:
            images: List of image dictionaries with 'image', 'caption', 'filename' keys
            key: Unique key for the component

        Returns:
            Index of selected image or None
        """
        if not images:
            st.info("No images to display")
            return None

        st.markdown("### 🖼️ Generated Images")

        # Grid layout
        cols_per_row = 3
        selected_index = None

        for i in range(0, len(images), cols_per_row):
            cols = st.columns(cols_per_row)

            for j, col in enumerate(cols):
                idx = i + j
                if idx < len(images):
                    with col:
                        img_data = images[idx]
                        image = img_data["image"]
                        caption = img_data.get("caption", f"Image {idx + 1}")
                        filename = img_data.get("filename", f"image_{idx + 1}.png")

                        st.image(image, caption=caption, use_container_width=True)

                        if st.button(f"Select", key=f"{key}_select_{idx}"):
                            selected_index = idx

                        # Download button
                        img_bytes = io.BytesIO()
                        image.save(img_bytes, format="PNG")
                        img_bytes = img_bytes.getvalue()

                        st.download_button(
                            "📥",
                            data=img_bytes,
                            file_name=filename,
                            mime="image/png",
                            key=f"{key}_download_{idx}",
                        )

        return selected_index


class ProgressTracker:
    """Progress tracking component for long operations"""

    @staticmethod
    def show_generation_progress():
        """Show image generation progress"""
        progress_container = st.container()

        with progress_container:
            progress_bar = st.progress(0)
            status_text = st.empty()

            steps = [
                "Initializing nano banana model...",
                "Processing voice command...",
                "Applying website theme...",
                "Generating image...",
                "Finalizing result...",
            ]

            for i, step in enumerate(steps):
                status_text.text(step)
                progress_bar.progress((i + 1) / len(steps))
                # In real implementation, this would be called at appropriate times

        return progress_container


class SettingsPanel:
    """Settings and configuration panel"""

    @staticmethod
    def render_sidebar():
        """Render settings in sidebar"""
        with st.sidebar:
            st.markdown("### ⚙️ Settings")

            # Quality settings
            with st.expander("🎨 Generation Settings"):
                quality = st.select_slider(
                    "Image Quality", ["Fast", "Balanced", "High Quality"], "Balanced"
                )

                resolution = st.selectbox(
                    "Resolution", ["1024x1024", "1024x768", "768x1024"], 0
                )

                experimental_features = st.checkbox(
                    "Enable experimental features", False
                )

            # Voice settings
            with st.expander("🎤 Voice Settings"):
                voice_sensitivity = st.slider("Microphone Sensitivity", 0, 100, 75)

                auto_transcribe = st.checkbox("Auto-transcribe recordings", True)

            # Debug mode
            debug_mode = st.checkbox("🐛 Debug Mode", False)

            if debug_mode:
                st.markdown("#### Debug Info")
                if "editing_history" in st.session_state:
                    st.write(
                        f"Commands in history: {len(st.session_state.editing_history)}"
                    )

                if "current_image" in st.session_state:
                    st.write("Current image loaded: ✅")

            return {
                "quality": quality,
                "resolution": resolution,
                "experimental_features": experimental_features,
                "voice_sensitivity": voice_sensitivity,
                "auto_transcribe": auto_transcribe,
                "debug_mode": debug_mode,
            }

