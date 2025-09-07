"""
Voice command processing and integration with image generation
"""

import streamlit as st
from typing import Optional, Dict, List, Tuple
from PIL import Image

from .recorder import voice_recorder, AudioProcessor
from .transcriber import get_voice_transcriber, CommandProcessor
from ..ai.prompt_engineering import PromptEngineer, WebsiteTheme, ImageCategory
from ..utils.helpers import add_to_history

class VoiceCommandProcessor:
    """Main processor for voice commands to image operations"""
    
    def __init__(self):
        """Initialize the voice command processor"""
        self.audio_processor = AudioProcessor()
        self.command_processor = CommandProcessor()
        
    def process_voice_command(
        self,
        context: Dict,
        key: str = "voice_processor"
    ) -> Tuple[bool, Optional[str], Optional[Dict]]:
        """
        Complete voice command processing pipeline
        
        Args:
            context: Context information (theme, category, existing images)
            key: Unique key for UI components
            
        Returns:
            Tuple of (success: bool, processed_command: str, command_data: dict)
        """
        st.markdown("## 🎤 Voice Command Processing")
        
        # Step 1: Record audio
        with st.container():
            st.markdown("### Step 1: Record Your Command")
            audio_data = voice_recorder.record_with_feedback(f"recorder_{key}")
            
            if not audio_data:
                return False, None, None
        
        # Step 2: Validate audio
        with st.container():
            st.markdown("### Step 2: Audio Validation")
            is_valid, validation_msg = self.audio_processor.validate_audio(audio_data)
            
            if not is_valid:
                st.error(f"❌ {validation_msg}")
                return False, None, None
            
            st.success(f"✅ {validation_msg}")
        
        # Step 3: Transcribe audio
        with st.container():
            st.markdown("### Step 3: Speech-to-Text Conversion")
            success, transcribed_text, error = get_voice_transcriber().transcribe_with_fallback(audio_data)
            
            if not success:
                st.error(f"❌ Transcription failed: {error}")
                st.info("💡 Try speaking more clearly or checking your microphone")
                return False, None, None
            
            st.success(f"✅ Transcribed: *\"{transcribed_text}\"*")
        
        # Step 4: Validate and enhance transcription
        with st.container():
            st.markdown("### Step 4: Command Analysis")
            is_valid, validation_msg = get_voice_transcriber().validate_transcription(transcribed_text)
            
            if not is_valid:
                st.error(f"❌ {validation_msg}")
                return False, None, None
            
            st.info(validation_msg)
            
            # Enhance command with context
            enhanced_command = get_voice_transcriber().enhance_command_for_context(
                transcribed_text, context
            )
            
            if enhanced_command != transcribed_text:
                st.info(f"💡 Enhanced command: *\"{enhanced_command}\"*")
        
        # Step 5: Analyze command intent
        with st.container():
            st.markdown("### Step 5: Intent Analysis")
            intent = self.command_processor.analyze_command_intent(enhanced_command)
            subjects = self.command_processor.extract_subjects(enhanced_command)
            
            intent_icons = {
                "generate": "🎨",
                "edit": "✏️", 
                "compose": "🔀",
                "unknown": "❓"
            }
            
            st.info(f"{intent_icons.get(intent, '❓')} **Intent**: {intent.title()}")
            st.info(f"🎯 **Subjects**: {', '.join(subjects)}")
        
        # Step 6: Create optimized prompt
        with st.container():
            st.markdown("### Step 6: Prompt Generation")
            optimized_prompt = self._create_optimized_prompt(
                enhanced_command, intent, context
            )
            
            st.success("✅ Optimized prompt generated")
            with st.expander("🔍 View Generated Prompt"):
                st.code(optimized_prompt, language="text")
        
        # Prepare command data
        command_data = {
            "original_command": transcribed_text,
            "enhanced_command": enhanced_command,
            "optimized_prompt": optimized_prompt,
            "intent": intent,
            "subjects": subjects,
            "context": context,
            "audio_data": audio_data
        }
        
        # Add to history
        add_to_history(enhanced_command, None)
        
        return True, optimized_prompt, command_data
    
    def _create_optimized_prompt(
        self,
        command: str,
        intent: str,
        context: Dict
    ) -> str:
        """
        Create optimized prompt based on command and context
        
        Args:
            command: Enhanced voice command
            intent: Command intent (generate, edit, compose)
            context: Context information
            
        Returns:
            Optimized prompt for image generation
        """
        theme = context.get('theme', WebsiteTheme.MODERN)
        category = context.get('category', ImageCategory.CONTENT_SUPPORT)
        
        if intent == "edit":
            return PromptEngineer.create_voice_to_prompt(command, {
                'theme': theme,
                'intent': 'edit'
            })
        elif intent == "compose":
            return f"Compose and blend: {command}. Professional web design quality, {theme.value} aesthetic."
        else:  # generate or unknown
            # Extract subject from command for generation
            return PromptEngineer.create_website_image_prompt(
                subject=command,
                theme=theme,
                category=category,
                lighting="soft_natural",
                additional_specs="voice-generated content"
            )
    
    def quick_voice_command(
        self,
        placeholder_text: str = "Describe the image you want...",
        key: str = "quick_voice"
    ) -> Optional[str]:
        """
        Quick voice command without full UI pipeline
        
        Args:
            placeholder_text: Placeholder text for the voice input
            key: Unique key for components
            
        Returns:
            Transcribed command or None
        """
        col1, col2 = st.columns([3, 1])
        
        with col1:
            st.text_input(
                "Or type your command:",
                placeholder=placeholder_text,
                key=f"text_input_{key}"
            )
        
        with col2:
            if st.button("🎤 Voice", key=f"voice_btn_{key}"):
                with st.spinner("🎤 Recording..."):
                    audio_data = voice_recorder.record_audio(f"quick_{key}")
                    
                    if audio_data:
                        with st.spinner("🔄 Converting to text..."):
                            success, text, error = get_voice_transcriber().transcribe_audio(audio_data)
                            
                            if success:
                                st.success(f"✅ Voice: \"{text}\"")
                                # Update the text input with transcribed text
                                st.session_state[f"text_input_{key}"] = text
                                st.rerun()
                            else:
                                st.error(f"❌ {error}")
        
        return st.session_state.get(f"text_input_{key}", "")

class VoiceUIManager:
    """Manage voice-related UI components"""
    
    @staticmethod
    def show_voice_status():
        """Show voice processing status in sidebar"""
        with st.sidebar:
            st.markdown("### 🎤 Voice Status")
            
            if 'last_voice_command' in st.session_state:
                st.success("✅ Last command recorded")
                st.text(st.session_state.last_voice_command[:50] + "...")
            else:
                st.info("🔇 No voice commands yet")
            
            if st.button("🔄 Reset Voice"):
                if 'last_voice_command' in st.session_state:
                    del st.session_state.last_voice_command
                st.rerun()
    
    @staticmethod
    def show_voice_tips():
        """Show voice command tips"""
        with st.expander("💡 Voice Command Tips"):
            st.markdown("""
            **For best results:**
            - Speak clearly and at normal pace
            - Use descriptive language
            - Mention the website theme if relevant
            - Be specific about colors, style, and mood
            
            **Example commands:**
            - *"Create a modern hero image for a tech startup"*
            - *"Edit this photo to have warmer lighting"*
            - *"Generate a minimalist background for a portfolio site"*
            - *"Combine these images into a professional banner"*
            """)
    
    @staticmethod
    def show_command_history():
        """Show recent voice commands in sidebar"""
        if 'voice_commands' in st.session_state and st.session_state.voice_commands:
            with st.sidebar:
                st.markdown("### 📝 Recent Voice Commands")
                
                for i, cmd in enumerate(reversed(st.session_state.voice_commands[-5:])):
                    with st.expander(f"Command {len(st.session_state.voice_commands) - i}"):
                        st.write(cmd.get('command', 'Unknown'))
                        st.caption(f"Intent: {cmd.get('intent', 'Unknown')}")

# Global processor instance
voice_processor = VoiceCommandProcessor()