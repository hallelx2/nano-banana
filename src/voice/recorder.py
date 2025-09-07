"""
Voice recording functionality using Streamlit components
"""

import streamlit as st
from streamlit_mic_recorder import mic_recorder
from typing import Optional, Tuple
import base64
import tempfile
import os

from ..utils.config import config

class VoiceRecorder:
    """Voice recording manager for Streamlit"""
    
    def __init__(self):
        """Initialize the voice recorder"""
        self.max_duration = config.max_voice_duration
        
    def record_audio(self, key: str = "voice_recorder") -> Optional[bytes]:
        """
        Record audio using Streamlit mic recorder
        
        Args:
            key: Unique key for the recorder component
            
        Returns:
            Audio data as bytes if recorded, None otherwise
        """
        st.markdown("### 🎤 Voice Command")
        st.info(f"Click the microphone to record your command (max {self.max_duration}s)")
        
        # Use streamlit-mic-recorder component
        audio_data = mic_recorder(
            start_prompt="🎤 Start Recording",
            stop_prompt="⏹️ Stop Recording",
            just_once=False,
            use_container_width=True,
            key=key
        )
        
        if audio_data is not None:
            # The component returns audio data as a dictionary
            if isinstance(audio_data, dict) and 'bytes' in audio_data:
                return audio_data['bytes']
            elif isinstance(audio_data, bytes):
                return audio_data
        
        return None
    
    def save_audio_temp(self, audio_bytes: bytes) -> str:
        """
        Save audio bytes to temporary file
        
        Args:
            audio_bytes: Audio data as bytes
            
        Returns:
            Path to temporary audio file
        """
        with tempfile.NamedTemporaryFile(delete=False, suffix='.wav') as temp_file:
            temp_file.write(audio_bytes)
            return temp_file.name
    
    def display_audio_player(self, audio_bytes: bytes) -> None:
        """
        Display audio player in Streamlit
        
        Args:
            audio_bytes: Audio data to display
        """
        if audio_bytes:
            st.audio(audio_bytes, format='audio/wav')
    
    def record_with_feedback(self, key: str = "main_recorder") -> Optional[bytes]:
        """
        Record audio with visual feedback and validation
        
        Args:
            key: Unique key for recorder
            
        Returns:
            Validated audio bytes or None
        """
        col1, col2 = st.columns([2, 1])
        
        with col1:
            audio_data = self.record_audio(key)
        
        with col2:
            if audio_data:
                st.success("✅ Audio recorded!")
                st.info("🔊 Playing back...")
                self.display_audio_player(audio_data)
                
                # Validation buttons
                col2_1, col2_2 = st.columns(2)
                with col2_1:
                    if st.button("✅ Use This", key=f"use_{key}"):
                        return audio_data
                with col2_2:
                    if st.button("🔄 Re-record", key=f"retry_{key}"):
                        st.rerun()
        
        return None
    
    def get_audio_duration_estimate(self, audio_bytes: bytes) -> float:
        """
        Estimate audio duration (rough calculation)
        
        Args:
            audio_bytes: Audio data
            
        Returns:
            Estimated duration in seconds
        """
        # Rough estimation based on file size
        # This is not precise but gives an approximate duration
        sample_rate = 44100  # Assuming standard sample rate
        bytes_per_sample = 2  # Assuming 16-bit audio
        channels = 1  # Assuming mono
        
        estimated_samples = len(audio_bytes) / (bytes_per_sample * channels)
        estimated_duration = estimated_samples / sample_rate
        
        return estimated_duration

class AudioProcessor:
    """Process recorded audio for voice commands"""
    
    @staticmethod
    def validate_audio(audio_bytes: bytes) -> Tuple[bool, str]:
        """
        Validate recorded audio quality and content
        
        Args:
            audio_bytes: Audio data to validate
            
        Returns:
            Tuple of (is_valid: bool, message: str)
        """
        if not audio_bytes:
            return False, "No audio data received"
        
        if len(audio_bytes) < 1000:  # Very small audio file
            return False, "Audio too short - please record a longer command"
        
        if len(audio_bytes) > 10 * 1024 * 1024:  # Larger than 10MB
            return False, "Audio file too large - please record a shorter command"
        
        return True, "Audio validation passed"
    
    @staticmethod
    def prepare_audio_for_transcription(audio_bytes: bytes) -> bytes:
        """
        Prepare audio data for transcription service
        
        Args:
            audio_bytes: Raw audio data
            
        Returns:
            Processed audio data ready for transcription
        """
        # For now, return as-is
        # Could add audio processing/normalization here
        return audio_bytes
    
    @staticmethod
    def detect_silence(audio_bytes: bytes, threshold: float = 0.01) -> bool:
        """
        Detect if audio contains mostly silence
        
        Args:
            audio_bytes: Audio data
            threshold: Silence detection threshold
            
        Returns:
            True if mostly silent, False otherwise
        """
        try:
            # Simple silence detection based on data variance
            if len(audio_bytes) < 100:
                return True
            
            # Calculate variance in audio data
            # This is a simplified approach
            audio_data = list(audio_bytes)
            mean_val = sum(audio_data) / len(audio_data)
            variance = sum((x - mean_val) ** 2 for x in audio_data) / len(audio_data)
            
            return variance < threshold * 255 * 255  # Normalized for byte values
            
        except Exception:
            # If detection fails, assume audio is valid
            return False

# Global recorder instance
voice_recorder = VoiceRecorder()