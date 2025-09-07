"""
Gemini 2.5 Flash Image client for nano banana model integration
"""

import os
from io import BytesIO
from typing import List, Optional, Tuple, Union

import streamlit as st
from google import genai
from PIL import Image

from ..utils.config import config
from ..utils.helpers import generate_unique_filename, resize_image_if_needed


class GeminiImageClient:
    """Client for interacting with Gemini 2.5 Flash Image model"""

    MODEL_ID = "gemini-2.5-flash-image-preview"

    def __init__(self):
        """Initialize the Gemini client with API key"""
        try:
            # Validate API key
            if not config.gemini_api_key:
                st.error(
                    "🔑 Gemini API key not found. Please set GEMINI_API_KEY in your .env file."
                )
                st.info("Get your API key from: https://aistudio.google.com")
                st.stop()

            self.client = genai.Client(apikey=config.gemini_api_key)
            self._test_connection()
        except Exception as e:
            st.error(f"❌ Failed to initialize Gemini client: {str(e)}")
            st.stop()

    def _test_connection(self) -> None:
        """Test the connection to Gemini API"""
        try:
            # Simple test generation
            response = self.client.models.generate_content(
                model="gemini-2.0-flash-exp",  # Use text model for testing
                contents=["Say hello in 2 words"],
            )
            if config.debug_mode:
                st.success("✅ Gemini API connection successful")
        except Exception as e:
            st.error(f"❌ Gemini API connection failed: {str(e)}")
            st.stop()

    def generate_image(
        self,
        prompt: str,
        filename: Optional[str] = None,
        input_images: Optional[List[Image.Image]] = None,
    ) -> Tuple[bool, Optional[str], Optional[str]]:
        """
        Generate or edit image using Gemini 2.5 Flash Image

        Args:
            prompt: Text description or editing instruction
            filename: Optional filename (generated if not provided)
            input_images: Optional list of input images for composition/editing

        Returns:
            Tuple of (success: bool, image_path: str, error_message: str)
        """
        try:
            # Prepare filename
            if not filename:
                filename = generate_unique_filename("nano_banana_image")

            # Prepare content for API call
            contents = [prompt]

            # Add input images if provided
            if input_images:
                # Resize images if needed and add to contents
                for img in input_images:
                    resized_img = resize_image_if_needed(img, config.max_image_size)
                    contents.append(resized_img)

            # Make API call to Gemini
            with st.spinner("🎨 Generating image with nano banana model..."):
                response = self.client.models.generate_content(
                    model=self.MODEL_ID, contents=contents
                )

            # Extract image from response
            image_saved = False
            image_path = None

            for part in response.candidates[0].content.parts:
                if part.inline_data is not None:
                    # Convert response to PIL Image
                    image = Image.open(BytesIO(part.inline_data.data))

                    # Ensure images directory exists
                    os.makedirs("images", exist_ok=True)

                    # Save image
                    image_path = f"images/{filename}"
                    image.save(image_path)
                    image_saved = True

                    if config.debug_mode:
                        st.success(f"✅ Image saved: {image_path}")

                    break

            if not image_saved:
                return False, None, "No image generated in response"

            return True, image_path, None

        except Exception as e:
            error_msg = f"Error generating image: {str(e)}"
            if config.debug_mode:
                st.error(error_msg)
            return False, None, error_msg

    def generate_and_display(
        self,
        prompt: str,
        input_images: Optional[List[Image.Image]] = None,
        caption: str = "Generated Image",
    ) -> Optional[Image.Image]:
        """
        Generate image and display it in Streamlit

        Args:
            prompt: Text description or editing instruction
            input_images: Optional input images for composition/editing
            caption: Caption for displayed image

        Returns:
            PIL Image if successful, None otherwise
        """
        success, image_path, error = self.generate_image(
            prompt, input_images=input_images
        )

        if success and image_path:
            try:
                image = Image.open(image_path)
                st.image(image, caption=caption, use_container_width=True)

                # Add download button
                img_bytes = BytesIO()
                image.save(img_bytes, format="PNG")
                img_bytes = img_bytes.getvalue()

                st.download_button(
                    label="📥 Download Image",
                    data=img_bytes,
                    file_name=os.path.basename(image_path),
                    mime="image/png",
                )

                return image

            except Exception as e:
                st.error(f"Error displaying image: {str(e)}")
                return None
        else:
            st.error(f"Failed to generate image: {error}")
            return None

    def edit_image_iteratively(
        self, original_image: Image.Image, edit_instruction: str
    ) -> Tuple[bool, Optional[Image.Image], Optional[str]]:
        """
        Edit an existing image using conversational editing

        Args:
            original_image: PIL Image to edit
            edit_instruction: Natural language editing instruction

        Returns:
            Tuple of (success: bool, edited_image: Image, error_message: str)
        """
        try:
            # Prepare the editing prompt
            prompt = f"Edit this image: {edit_instruction}"

            success, image_path, error = self.generate_image(
                prompt=prompt, input_images=[original_image]
            )

            if success and image_path:
                edited_image = Image.open(image_path)
                return True, edited_image, None
            else:
                return False, None, error

        except Exception as e:
            return False, None, f"Error editing image: {str(e)}"

    def compose_images(
        self, images: List[Image.Image], composition_instruction: str
    ) -> Tuple[bool, Optional[Image.Image], Optional[str]]:
        """
        Compose multiple images using Gemini's multi-image composition

        Args:
            images: List of PIL Images to compose (max 3)
            composition_instruction: How to compose the images

        Returns:
            Tuple of (success: bool, composed_image: Image, error_message: str)
        """
        if len(images) > 3:
            return False, None, "Maximum 3 images allowed for composition"

        try:
            success, image_path, error = self.generate_image(
                prompt=composition_instruction, input_images=images
            )

            if success and image_path:
                composed_image = Image.open(image_path)
                return True, composed_image, None
            else:
                return False, None, error

        except Exception as e:
            return False, None, f"Error composing images: {str(e)}"

    def maintain_character_consistency(
        self, base_character_image: Image.Image, new_context_instruction: str
    ) -> Tuple[bool, Optional[Image.Image], Optional[str]]:
        """
        Maintain character consistency across different contexts

        Args:
            base_character_image: Reference character image
            new_context_instruction: Description of new context/scene

        Returns:
            Tuple of (success: bool, new_image: Image, error_message: str)
        """
        try:
            # Use specific prompt pattern for character consistency
            prompt = f"Show this exact character in {new_context_instruction}, maintaining identical appearance and features"

            success, image_path, error = self.generate_image(
                prompt=prompt, input_images=[base_character_image]
            )

            if success and image_path:
                new_image = Image.open(image_path)
                return True, new_image, None
            else:
                return False, None, error

        except Exception as e:
            return False, None, f"Error maintaining character consistency: {str(e)}"


# Global client instance (lazy-loaded)
gemini_client = None


def get_gemini_client():
    """Get or create the global Gemini client instance"""
    global gemini_client
    if gemini_client is None:
        gemini_client = GeminiImageClient()
    return gemini_client

