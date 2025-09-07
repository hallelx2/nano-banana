"""
Voice transcription using ElevenLabs API
"""

import streamlit as st
from elevenlabs import ElevenLabs
from typing import Optional, Tuple
import tempfile
import os

from ..utils.config import config

class VoiceTranscriber:
    """Handle voice-to-text transcription using ElevenLabs"""
    
    def __init__(self):
        """Initialize ElevenLabs client"""
        try:
            if not config.elevenlabs_api_key:
                st.error("🔑 ElevenLabs API key not found. Please set ELEVENLABS_API_KEY in your .env file.")
                st.info("Get your API key from: https://elevenlabs.io")
                st.stop()
                
            self.client = ElevenLabs(api_key=config.elevenlabs_api_key)
            if config.debug_mode:
                st.success("✅ ElevenLabs client initialized")
        except Exception as e:
            st.error(f"❌ Failed to initialize ElevenLabs client: {str(e)}")
            self.client = None
    
    def transcribe_audio(self, audio_bytes: bytes) -> Tuple[bool, Optional[str], Optional[str]]:
        """
        Transcribe audio bytes to text using ElevenLabs
        
        Args:
            audio_bytes: Audio data to transcribe
            
        Returns:
            Tuple of (success: bool, transcribed_text: str, error_message: str)
        """
        if not self.client:
            return False, None, "ElevenLabs client not initialized"
        
        if not audio_bytes:
            return False, None, "No audio data provided"
        
        try:
            # Save audio to temporary file (ElevenLabs expects file input)
            with tempfile.NamedTemporaryFile(delete=False, suffix='.wav') as temp_file:
                temp_file.write(audio_bytes)
                temp_file_path = temp_file.name
            
            try:
                # Use ElevenLabs Speech-to-Text
                with st.spinner("🔄 Converting speech to text..."):
                    with open(temp_file_path, 'rb') as audio_file:
                        # Note: ElevenLabs API might have different method names
                        # This is a placeholder - adjust based on actual API
                        transcription = self.client.speech_to_text.transcribe(
                            audio=audio_file,
                            model="whisper-1"  # or whatever model is available
                        )
                
                if transcription and hasattr(transcription, 'text'):
                    transcribed_text = transcription.text.strip()
                elif isinstance(transcription, str):
                    transcribed_text = transcription.strip()
                else:
                    return False, None, "Invalid transcription response format"
                
                if not transcribed_text:
                    return False, None, "No speech detected in audio"
                
                if config.debug_mode:
                    st.success(f"✅ Transcribed: '{transcribed_text}'")
                
                return True, transcribed_text, None
                
            finally:
                # Clean up temporary file
                if os.path.exists(temp_file_path):
                    os.unlink(temp_file_path)
                    
        except Exception as e:
            error_msg = f"Transcription failed: {str(e)}"
            if config.debug_mode:
                st.error(error_msg)
            return False, None, error_msg
    
    def transcribe_with_fallback(self, audio_bytes: bytes) -> Tuple[bool, Optional[str], Optional[str]]:
        """
        Transcribe with fallback to alternative methods
        
        Args:
            audio_bytes: Audio data to transcribe
            
        Returns:
            Tuple of (success: bool, transcribed_text: str, error_message: str)
        """
        # Try ElevenLabs first
        success, text, error = self.transcribe_audio(audio_bytes)
        
        if success:
            return success, text, error
        
        # If ElevenLabs fails, try browser-based speech recognition as fallback
        if config.debug_mode:
            st.warning("⚠️ ElevenLabs transcription failed, trying fallback...")
        
        return self._browser_speech_fallback(audio_bytes)
    
    def _browser_speech_fallback(self, audio_bytes: bytes) -> Tuple[bool, Optional[str], Optional[str]]:
        """
        Fallback transcription using browser Speech Recognition API
        Note: This is a placeholder for browser-based speech recognition
        """
        try:
            # This would require a JavaScript component or different approach
            # For now, return a helpful error message
            return False, None, "Primary transcription failed. Please try recording again or check your internet connection."
            
        except Exception as e:
            return False, None, f"Fallback transcription failed: {str(e)}"
    
    def validate_transcription(self, text: str) -> Tuple[bool, str]:
        """
        Validate transcribed text for image editing commands
        
        Args:
            text: Transcribed text to validate
            
        Returns:
            Tuple of (is_valid: bool, message: str)
        """
        if not text or len(text.strip()) == 0:
            return False, "No text detected in audio"
        
        if len(text.strip()) < 3:
            return False, "Command too short - please provide more detailed instructions"
        
        if len(text) > 500:
            return False, "Command too long - please provide a more concise instruction"
        
        # Check for common image editing keywords
        image_keywords = [
            "image", "picture", "photo", "generate", "create", "make", "edit", "change",
            "modify", "adjust", "add", "remove", "color", "lighting", "background",
            "style", "theme", "website", "design"
        ]
        
        text_lower = text.lower()
        if not any(keyword in text_lower for keyword in image_keywords):
            # Still valid, but provide a helpful suggestion
            return True, f"Transcribed: '{text}' - This will be interpreted as an image generation command"
        
        return True, f"Valid command transcribed: '{text}'"
    
    def enhance_command_for_context(self, transcribed_text: str, context: dict) -> str:
        """
        Enhance transcribed command with context information
        
        Args:
            transcribed_text: Raw transcribed text
            context: Context information (theme, category, etc.)
            
        Returns:
            Enhanced command with context
        """
        enhanced_command = transcribed_text.strip()
        
        # Add context hints if the command seems generic
        if len(enhanced_command.split()) < 5:  # Short commands
            theme = context.get('theme', 'modern')
            category = context.get('category', 'general')
            
            if 'website' not in enhanced_command.lower():
                enhanced_command += f" for {theme} website"
            
            if category and category != 'general':
                enhanced_command += f" as {category} image"
        
        return enhanced_command

class CommandProcessor:
    """Process and analyze voice commands for image operations"""
    
    GENERATION_KEYWORDS = [
        "create", "generate", "make", "design", "build", "produce", "craft"
    ]
    
    EDITING_KEYWORDS = [
        "edit", "change", "modify", "adjust", "fix", "improve", "enhance",
        "update", "refine", "alter", "transform"
    ]
    
    COMPOSITION_KEYWORDS = [
        "combine", "merge", "blend", "compose", "mix", "join", "unite"
    ]
    
    @classmethod
    def analyze_command_intent(cls, command: str) -> str:
        """
        Analyze command to determine intent (generation, editing, composition)
        
        Args:
            command: Transcribed voice command
            
        Returns:
            Intent type: 'generate', 'edit', 'compose', or 'unknown'
        """
        command_lower = command.lower()
        
        if any(keyword in command_lower for keyword in cls.EDITING_KEYWORDS):
            return "edit"
        elif any(keyword in command_lower for keyword in cls.COMPOSITION_KEYWORDS):
            return "compose"
        elif any(keyword in command_lower for keyword in cls.GENERATION_KEYWORDS):
            return "generate"
        else:
            # Default to generation for ambiguous commands
            return "generate"
    
    @classmethod
    def extract_subjects(cls, command: str) -> list:
        """
        Extract main subjects from voice command
        
        Args:
            command: Voice command text
            
        Returns:
            List of identified subjects
        """
        # Simple subject extraction - could be enhanced with NLP
        words = command.lower().split()
        
        # Common subjects that might be mentioned
        subjects = []
        
        # Look for nouns that might be subjects
        subject_keywords = [
            "logo", "banner", "background", "photo", "image", "picture",
            "button", "icon", "header", "footer", "sidebar", "product",
            "person", "building", "landscape", "car", "food", "animal"
        ]
        
        for word in words:
            if word in subject_keywords:
                subjects.append(word)
        
        return subjects if subjects else ["general image"]

# Global transcriber instance (lazy-loaded)
voice_transcriber = None

def get_voice_transcriber():
    """Get or create the global voice transcriber instance"""
    global voice_transcriber
    if voice_transcriber is None:
        voice_transcriber = VoiceTranscriber()
    return voice_transcriber