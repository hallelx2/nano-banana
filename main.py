"""
Nano Banana - Voice-controlled image editing for website themes
Main Streamlit application
"""

import os
from typing import List, Optional

import streamlit as st
from PIL import Image

# Configure Streamlit page
st.set_page_config(
    page_title="Nano Banana - Voice Image Editor",
    page_icon="🍌",
    layout="wide",
    initial_sidebar_state="expanded",
)

from src.ai.gemini_client import get_gemini_client
from src.ai.prompt_engineering import ImageCategory, WebsiteTheme
# Import application modules
from src.ui.components import (CategorySelector, ImageEditor, ImageGallery,
                               ImageUploader, SettingsPanel, ThemeSelector)
from src.utils.config import config
from src.utils.helpers import add_to_history, show_history_sidebar
from src.voice.processor import VoiceUIManager, voice_processor


def initialize_session_state():
    """Initialize Streamlit session state variables"""
    if "current_image" not in st.session_state:
        st.session_state.current_image = None

    if "generated_images" not in st.session_state:
        st.session_state.generated_images = []

    if "editing_history" not in st.session_state:
        st.session_state.editing_history = []

    if "voice_commands" not in st.session_state:
        st.session_state.voice_commands = []

    if "selected_theme" not in st.session_state:
        st.session_state.selected_theme = WebsiteTheme.MODERN

    if "selected_category" not in st.session_state:
        st.session_state.selected_category = ImageCategory.CONTENT_SUPPORT


def render_header():
    """Render application header"""
    st.title("🍌 Nano Banana")
    st.markdown("### Voice-Controlled Image Editing for Website Themes")
    st.markdown("*Powered by Gemini 2.5 Flash Image & ElevenLabs*")

    # Feature highlights
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("🎤 Voice Control", "Advanced")

    with col2:
        st.metric("🎨 AI Generation", "Gemini 2.5")

    with col3:
        st.metric("🌐 Website Themes", "15+ Styles")

    with col4:
        st.metric("✏️ Image Editing", "Conversational")


def render_main_interface():
    """Render the main application interface"""
    # Create tabs for different modes
    tab1, tab2, tab3, tab4 = st.tabs(
        ["🎨 Generate", "✏️ Edit", "🔀 Compose", "📂 Gallery"]
    )

    with tab1:
        render_generation_tab()

    with tab2:
        render_editing_tab()

    with tab3:
        render_composition_tab()

    with tab4:
        render_gallery_tab()


def render_generation_tab():
    """Render image generation interface"""
    st.markdown("## 🎨 Generate New Images")

    col1, col2 = st.columns([1, 2])

    with col1:
        # Theme and category selection
        theme = ThemeSelector.render("gen_theme")
        category = CategorySelector.render("gen_category")

        st.session_state.selected_theme = theme
        st.session_state.selected_category = category

    with col2:
        st.markdown("### 🎤 Voice Command or Text Input")

        # Voice or text input options
        input_mode = st.radio(
            "Input method:",
            ["Voice Command", "Text Description"],
            key="gen_input_mode",
            horizontal=True,
        )

        if input_mode == "Voice Command":
            # Voice command processing
            context = {"theme": theme, "category": category, "mode": "generation"}

            if st.button("🎤 Start Voice Command", key="gen_voice_btn"):
                success, prompt, command_data = voice_processor.process_voice_command(
                    context, "generation"
                )

                if success and prompt:
                    # Generate image
                    with st.spinner("🎨 Generating image..."):
                        generated_image = get_gemini_client().generate_and_display(
                            prompt=prompt,
                            caption=f"Generated: {command_data['enhanced_command'][:50]}...",
                        )

                        if generated_image:
                            # Add to gallery
                            st.session_state.generated_images.append(
                                {
                                    "image": generated_image,
                                    "caption": command_data["enhanced_command"][:100]
                                    + "...",
                                    "filename": f"nano_banana_gen_{len(st.session_state.generated_images) + 1}.png",
                                    "prompt": prompt,
                                    "theme": theme.value,
                                    "category": category.value,
                                }
                            )

                            st.success("✅ Image generated and added to gallery!")

        else:  # Text Description
            text_description = st.text_area(
                "Describe the image you want:",
                placeholder="e.g., 'A modern hero image with a laptop and coffee for a tech startup'",
                key="gen_text_input",
            )

            if st.button("🎨 Generate Image", key="gen_text_btn") and text_description:
                from src.ai.prompt_engineering import PromptEngineer

                # Create optimized prompt
                optimized_prompt = PromptEngineer.create_website_image_prompt(
                    subject=text_description,
                    theme=theme,
                    category=category,
                    lighting="soft_natural",
                )

                # Generate image
                with st.spinner("🎨 Generating image..."):
                    generated_image = get_gemini_client().generate_and_display(
                        prompt=optimized_prompt,
                        caption=f"Generated: {text_description[:50]}...",
                    )

                    if generated_image:
                        # Add to gallery
                        st.session_state.generated_images.append(
                            {
                                "image": generated_image,
                                "caption": text_description[:100] + "...",
                                "filename": f"nano_banana_gen_{len(st.session_state.generated_images) + 1}.png",
                                "prompt": optimized_prompt,
                                "theme": theme.value,
                                "category": category.value,
                            }
                        )

                        st.success("✅ Image generated and added to gallery!")


def render_editing_tab():
    """Render image editing interface"""
    st.markdown("## ✏️ Edit Existing Images")

    col1, col2 = st.columns([1, 2])

    with col1:
        # Image upload
        uploaded_images = ImageUploader.render("edit_upload", multiple=False)

        if uploaded_images:
            st.session_state.current_image = uploaded_images[0]

        # Or select from gallery
        if st.session_state.generated_images:
            st.markdown("### Or select from gallery:")
            gallery_options = [
                f"Image {i+1}: {img['caption'][:30]}..."
                for i, img in enumerate(st.session_state.generated_images)
            ]

            selected_gallery_idx = st.selectbox(
                "Choose from gallery:",
                options=range(len(gallery_options)),
                format_func=lambda i: gallery_options[i],
                key="edit_gallery_select",
            )

            if st.button("Use Selected Image", key="use_gallery_img"):
                st.session_state.current_image = st.session_state.generated_images[
                    selected_gallery_idx
                ]["image"]

    with col2:
        if st.session_state.current_image:
            st.markdown("### Current Image")
            st.image(st.session_state.current_image, use_container_width=True)

            st.markdown("### 🎤 Voice Editing Command")

            edit_mode = st.radio(
                "Editing method:",
                ["Voice Command", "Text Instruction"],
                key="edit_mode",
                horizontal=True,
            )

            if edit_mode == "Voice Command":
                context = {
                    "theme": st.session_state.selected_theme,
                    "mode": "editing",
                    "has_image": True,
                }

                if st.button("🎤 Voice Edit Command", key="edit_voice_btn"):
                    success, prompt, command_data = (
                        voice_processor.process_voice_command(context, "editing")
                    )

                    if success and prompt:
                        # Edit image
                        with st.spinner("✏️ Editing image..."):
                            (
                                success,
                                edited_image,
                                error,
                            ) = get_gemini_client().edit_image_iteratively(
                                st.session_state.current_image,
                                command_data["enhanced_command"],
                            )

                            if success and edited_image:
                                st.markdown("### ✅ Edited Result")
                                st.image(
                                    edited_image,
                                    caption="Edited Image",
                                    use_container_width=True,
                                )

                                # Add to gallery
                                st.session_state.generated_images.append(
                                    {
                                        "image": edited_image,
                                        "caption": f"Edited: {command_data['enhanced_command'][:50]}...",
                                        "filename": f"nano_banana_edit_{len(st.session_state.generated_images) + 1}.png",
                                        "prompt": prompt,
                                        "theme": st.session_state.selected_theme.value,
                                        "category": "edited",
                                    }
                                )

                                # Update current image
                                st.session_state.current_image = edited_image
                            else:
                                st.error(f"❌ Editing failed: {error}")

            else:  # Text Instruction
                edit_instruction = st.text_area(
                    "Describe your edit:",
                    placeholder="e.g., 'Make the lighting warmer', 'Change background to blue', 'Add more contrast'",
                    key="edit_text_input",
                )

                if st.button("✏️ Apply Edit", key="edit_text_btn") and edit_instruction:
                    with st.spinner("✏️ Editing image..."):
                        (
                            success,
                            edited_image,
                            error,
                        ) = get_gemini_client().edit_image_iteratively(
                            st.session_state.current_image, edit_instruction
                        )

                        if success and edited_image:
                            st.markdown("### ✅ Edited Result")
                            st.image(
                                edited_image,
                                caption="Edited Image",
                                use_container_width=True,
                            )

                            # Add to gallery
                            st.session_state.generated_images.append(
                                {
                                    "image": edited_image,
                                    "caption": f"Edited: {edit_instruction[:50]}...",
                                    "filename": f"nano_banana_edit_{len(st.session_state.generated_images) + 1}.png",
                                    "prompt": edit_instruction,
                                    "theme": st.session_state.selected_theme.value,
                                    "category": "edited",
                                }
                            )

                            # Update current image
                            st.session_state.current_image = edited_image
                        else:
                            st.error(f"❌ Editing failed: {error}")
        else:
            st.info("📤 Upload an image or select from gallery to start editing")


def render_composition_tab():
    """Render image composition interface"""
    st.markdown("## 🔀 Compose Multiple Images")

    col1, col2 = st.columns([1, 2])

    with col1:
        # Upload multiple images
        uploaded_images = ImageUploader.render(
            "compose_upload", multiple=True, max_files=3
        )

        if len(uploaded_images) < 2:
            st.info("Upload at least 2 images to compose them together")

    with col2:
        if len(uploaded_images) >= 2:
            st.markdown("### Images to Compose")
            for i, img in enumerate(uploaded_images):
                st.image(img, caption=f"Image {i+1}", width=200)

            st.markdown("### 🎤 Composition Instruction")

            composition_mode = st.radio(
                "Instruction method:",
                ["Voice Command", "Text Description"],
                key="compose_mode",
                horizontal=True,
            )

            if composition_mode == "Voice Command":
                context = {
                    "theme": st.session_state.selected_theme,
                    "mode": "composition",
                    "image_count": len(uploaded_images),
                }

                if st.button("🎤 Voice Composition", key="compose_voice_btn"):
                    success, prompt, command_data = (
                        voice_processor.process_voice_command(context, "composition")
                    )

                    if success and prompt:
                        with st.spinner("🔀 Composing images..."):
                            (
                                success,
                                composed_image,
                                error,
                            ) = get_gemini_client().compose_images(
                                uploaded_images, command_data["enhanced_command"]
                            )

                            if success and composed_image:
                                st.markdown("### ✅ Composed Result")
                                st.image(
                                    composed_image,
                                    caption="Composed Image",
                                    use_container_width=True,
                                )

                                # Add to gallery
                                st.session_state.generated_images.append(
                                    {
                                        "image": composed_image,
                                        "caption": f"Composed: {command_data['enhanced_command'][:50]}...",
                                        "filename": f"nano_banana_compose_{len(st.session_state.generated_images) + 1}.png",
                                        "prompt": prompt,
                                        "theme": st.session_state.selected_theme.value,
                                        "category": "composed",
                                    }
                                )
                            else:
                                st.error(f"❌ Composition failed: {error}")

            else:  # Text Description
                composition_instruction = st.text_area(
                    "Describe how to compose the images:",
                    placeholder="e.g., 'Blend these images into a professional banner', 'Create a collage for website header'",
                    key="compose_text_input",
                )

                if (
                    st.button("🔀 Compose Images", key="compose_text_btn")
                    and composition_instruction
                ):
                    with st.spinner("🔀 Composing images..."):
                        success, composed_image, error = gemini_client.compose_images(
                            uploaded_images, composition_instruction
                        )

                        if success and composed_image:
                            st.markdown("### ✅ Composed Result")
                            st.image(
                                composed_image,
                                caption="Composed Image",
                                use_container_width=True,
                            )

                            # Add to gallery
                            st.session_state.generated_images.append(
                                {
                                    "image": composed_image,
                                    "caption": f"Composed: {composition_instruction[:50]}...",
                                    "filename": f"nano_banana_compose_{len(st.session_state.generated_images) + 1}.png",
                                    "prompt": composition_instruction,
                                    "theme": st.session_state.selected_theme.value,
                                    "category": "composed",
                                }
                            )
                        else:
                            st.error(f"❌ Composition failed: {error}")


def render_gallery_tab():
    """Render image gallery"""
    st.markdown("## 📂 Image Gallery")

    if not st.session_state.generated_images:
        st.info(
            "No images generated yet. Use the Generate, Edit, or Compose tabs to create images."
        )
        return

    # Gallery controls
    col1, col2, col3 = st.columns([1, 1, 1])

    with col1:
        if st.button("🗑️ Clear Gallery", key="clear_gallery"):
            st.session_state.generated_images = []
            st.rerun()

    with col2:
        sort_by = st.selectbox(
            "Sort by:", ["Most Recent", "Theme", "Category"], key="gallery_sort"
        )

    with col3:
        st.write(f"**Total Images:** {len(st.session_state.generated_images)}")

    # Display gallery
    selected_idx = ImageGallery.render(
        st.session_state.generated_images, "main_gallery"
    )

    # Show details for selected image
    if selected_idx is not None:
        selected_img_data = st.session_state.generated_images[selected_idx]

        st.markdown("### 🔍 Image Details")
        col1, col2 = st.columns([1, 2])

        with col1:
            st.image(selected_img_data["image"], use_container_width=True)

        with col2:
            st.markdown(f"**Caption:** {selected_img_data['caption']}")
            st.markdown(f"**Theme:** {selected_img_data['theme']}")
            st.markdown(f"**Category:** {selected_img_data['category']}")

            with st.expander("🔍 View Prompt"):
                st.code(selected_img_data["prompt"], language="text")

            if st.button("✏️ Edit This Image", key="edit_selected"):
                st.session_state.current_image = selected_img_data["image"]
                st.switch_page("Edit")


def render_sidebar():
    """Render sidebar with settings and info"""
    # Settings
    settings = SettingsPanel.render_sidebar()

    # Voice status and tips
    VoiceUIManager.show_voice_status()
    VoiceUIManager.show_voice_tips()

    # History
    show_history_sidebar()

    # About
    with st.sidebar:
        with st.expander("ℹ️ About Nano Banana"):
            st.markdown(
                """
            **Nano Banana** is a voice-controlled image editing application designed for website creators.
            
            **Features:**
            - 🎤 Voice-controlled image generation
            - 🎨 Website theme-aware styling
            - ✏️ Conversational image editing
            - 🔀 Multi-image composition
            - 🌐 15+ website themes
            
            **Powered by:**
            - Gemini 2.5 Flash Image (Nano Banana)
            - ElevenLabs Voice API
            - Streamlit
            """
            )


def main():
    """Main application entry point"""
    # Initialize session state
    initialize_session_state()

    # Render application
    render_header()
    render_sidebar()
    render_main_interface()

    # Footer
    st.markdown("---")
    st.markdown(
        "*Built for the Google AI Gemini API Developer Challenge - "
        "Showcasing conversational image editing and website theme intelligence*"
    )


if __name__ == "__main__":
    main()
