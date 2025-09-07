"""
Configuration management for Nano Banana application
"""

import os
import streamlit as st
from dotenv import load_dotenv
from typing import Optional

class Config:
    """Application configuration manager"""
    
    def __init__(self, validate_keys: bool = True):
        load_dotenv()
        if validate_keys:
            self._validate_required_keys()
    
    @property
    def gemini_api_key(self) -> str:
        """Get Gemini API key from environment or Streamlit secrets"""
        key = os.getenv("GEMINI_API_KEY")
        if not key and hasattr(st, 'secrets'):
            key = st.secrets.get("GEMINI_API_KEY")
        return key or ""
    
    @property
    def elevenlabs_api_key(self) -> str:
        """Get ElevenLabs API key from environment or Streamlit secrets"""
        key = os.getenv("ELEVENLABS_API_KEY")
        if not key and hasattr(st, 'secrets'):
            key = st.secrets.get("ELEVENLABS_API_KEY")
        return key or ""
    
    @property
    def gemini_project_id(self) -> Optional[str]:
        """Get optional Gemini project ID"""
        return os.getenv("GEMINI_PROJECT_ID")
    
    @property
    def max_image_size(self) -> int:
        """Maximum image size for processing"""
        return int(os.getenv("MAX_IMAGE_SIZE", 1024))
    
    @property
    def max_voice_duration(self) -> int:
        """Maximum voice recording duration in seconds"""
        return int(os.getenv("MAX_VOICE_DURATION", 30))
    
    @property
    def debug_mode(self) -> bool:
        """Debug mode flag"""
        return os.getenv("DEBUG_MODE", "false").lower() == "true"
    
    def _validate_required_keys(self) -> None:
        """Validate that required API keys are present"""
        if not self.gemini_api_key:
            st.error("🔑 Gemini API key not found. Please set GEMINI_API_KEY in your .env file or Streamlit secrets.")
            st.info("Get your API key from: https://aistudio.google.com")
            st.stop()
        
        if not self.elevenlabs_api_key:
            st.error("🔑 ElevenLabs API key not found. Please set ELEVENLABS_API_KEY in your .env file or Streamlit secrets.")
            st.info("Get your API key from: https://elevenlabs.io")
            st.stop()

# Global config instance
config = Config(validate_keys=False)  # Will validate when actually used in Streamlit