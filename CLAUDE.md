# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

**Nano Banana** - A Streamlit web application for voice-controlled image editing, specifically designed for the Google AI Gemini API Developer Challenge. The application allows users to edit images using voice commands and AI to fit website themes and storytelling needs.

### Core Features
- Voice-controlled image editing using ElevenLabs API
- AI-powered image generation and modification with Gemini 2.5 Flash Image features
- Website theme-aware image adaptation
- Streamlit-based interactive UI
- Modular architecture with advanced prompt engineering

## Technology Stack

- **UI Framework**: Streamlit (latest features)
- **Voice Processing**: ElevenLabs API
- **AI/ML**: Google Generative AI, Gemini 2.5 Flash Image ("nano banana" model)
- **Image Processing**: PIL (Pillow)
- **Package Management**: uv
- **Python Version**: 3.12

### Core Dependencies
```bash
uv add streamlit google-genai elevenlabs python-dotenv pillow
uv add --dev pytest black isort mypy streamlit-testing
```

## Development Commands

### Environment Setup
```bash
# Activate virtual environment (already created)
source .venv/bin/activate

# Install dependencies
uv add streamlit google-generativeai elevenlabs

# Install development dependencies
uv add --dev pytest black isort mypy streamlit-testing

# Sync dependencies
uv sync
```

### Running the Application
```bash
# Run Streamlit app
streamlit run main.py

# Run with specific port
streamlit run main.py --server.port 8501
```

### Development Tools
```bash
# Format code
black .
isort .

# Type checking
mypy .

# Run tests
pytest

# Install new packages
uv add package-name

# Remove packages
uv remove package-name
```

## Architecture Guidelines

### Modular Structure
The application should follow this modular architecture:

```
nano-banana/
├── main.py                 # Streamlit entry point
├── src/
│   ├── voice/
│   │   ├── __init__.py
│   │   ├── recorder.py     # Voice recording functionality
│   │   ├── transcriber.py  # ElevenLabs integration
│   │   └── processor.py    # Voice command processing
│   ├── ai/
│   │   ├── __init__.py
│   │   ├── gemini_client.py    # Gemini API integration
│   │   ├── nano_banana.py      # Nano banana model integration
│   │   └── prompt_engineering.py  # Advanced prompts
│   ├── image/
│   │   ├── __init__.py
│   │   ├── editor.py       # Image editing operations
│   │   ├── uploader.py     # File upload handling
│   │   └── processor.py    # Image processing utilities
│   ├── ui/
│   │   ├── __init__.py
│   │   ├── components.py   # Reusable UI components
│   │   ├── pages.py        # Multi-page structure
│   │   └── styling.py      # Custom CSS and styling
│   └── utils/
│       ├── __init__.py
│       ├── config.py       # Configuration management
│       └── helpers.py      # Common utilities
├── tests/                  # Test files
├── requirements.txt        # For deployment
└── README.md
```

### Key Design Principles

1. **Voice-First Interaction**: Design UI to prominently feature voice input with visual feedback
2. **Real-time Processing**: Implement streaming responses for better UX
3. **Theme Intelligence**: Build context-aware prompts that understand website themes and content needs
4. **Error Handling**: Robust error handling for API failures and voice processing issues
5. **State Management**: Use Streamlit session state for managing user interactions and AI responses

### API Integration Guidelines

#### ElevenLabs Voice API
- Implement real-time voice transcription
- Handle audio streaming and processing
- Provide clear voice command feedback

#### Gemini 2.5 Flash Image ("Nano Banana") Features
**Model ID**: `gemini-2.5-flash-image-preview`

**Key Capabilities**:
- **Conversational Editing**: Edit images through natural language without starting over
- **Multi-Image Composition**: Combine up to 3 images intelligently 
- **Character Consistency**: Maintain identical characters across different scenes
- **High-Fidelity Text Rendering**: Add clear, readable text directly in images (25 chars max)
- **Real-World Reasoning**: Smart edits that understand object relationships
- **Style Transfer**: Change aesthetic styles while preserving structure

**API Limitations**:
- 20 images per minute
- 200 requests per day (free tier)
- ~1,290 tokens per image (~$0.039 cost)
- Rate limit: $30 per million tokens

**Implementation Pattern**:
```python
from google import genai
from PIL import Image
from io import BytesIO

client = genai.Client(apikey=os.getenv("GEMINI_API_KEY"))

response = client.models.generate_content(
    model="gemini-2.5-flash-image-preview",
    contents=[prompt, optional_images]
)

# Extract and save image
for part in response.candidates[0].content.parts:
    if part.inline_data is not None:
        image = Image.open(BytesIO(part.inline_data.data))
        image.save("output.png")
```

#### Prompt Engineering Strategy

**Voice-to-Image Prompt Translation**: Convert natural voice commands into effective visual prompts

**Core Techniques**:

1. **Camera Control**:
   - `"Wide angle shot"` - Capture more of the scene
   - `"Macro shot"` - Focus on details
   - `"Low angle shot"` - Looking up for drama
   - `"Bird's eye view"` - Looking down from above
   - `"85mm portrait lens"` - Shallow depth of field

2. **Lighting & Mood**:
   - `"Golden hour lighting"` - Warm, inviting atmosphere
   - `"Dramatic lighting"` - Strong contrast and intensity
   - `"Soft natural light"` - Gentle, even illumination
   - `"Studio lighting"` - Clean, professional setup
   - `"Backlit"` - Light from behind subject

3. **Style Direction**:
   - `"Minimalist style"` - Clean lines, simple composition
   - `"Vintage aesthetic"` - Nostalgic, weathered elements
   - `"Industrial design"` - Raw materials, exposed elements
   - `"Scandinavian style"` - Light woods, cozy textures
   - `"Art deco"` - Geometric patterns, metallic accents

4. **Website Theme Categories**:
   - **Hero Images**: "Professional, engaging, brand-aligned"
   - **Product Showcase**: "Clean background, optimal lighting, detailed"
   - **Background Elements**: "Subtle, non-distracting, theme-consistent"
   - **Content Support**: "Complementary, story-enhancing, cohesive"

5. **Advanced Features Integration**:
   - **Iterative Editing**: `"Refine this [element] with [specific changes], maintaining [preserved aspects]"`
   - **Multi-Image Composition**: Combine website elements with branded assets
   - **Character Consistency**: `"This exact [character/mascot] in [new context], maintaining identical [specific features]"`
   - **Style Transfer**: `"Change this [object] to [style] while preserving [structure]"`

**Prompt Templates for Website Image Adaptation**:
```python
# Hero image adaptation
"Wide angle shot of [original subject], [website theme] aesthetic, [lighting mood], professional web design quality"

# Product showcase refinement  
"Studio lighting setup, [product] on [theme-appropriate background], clean composition, e-commerce ready"

# Background element creation
"Subtle [theme element], soft focus, [color palette], non-distracting website background"

# Brand consistency
"This exact [brand element] integrated into [website context], maintaining [brand colors/style]"
```

### Environment Variables
Store sensitive information in `.env` file:
```bash
# Required API Keys
ELEVENLABS_API_KEY=your_elevenlabs_key_here
GEMINI_API_KEY=your_google_ai_studio_key_here

# Optional Configuration
GEMINI_PROJECT_ID=your_project_id  # if using existing Google Cloud project
```

**API Key Setup Process**:

1. **Google AI Studio Setup**:
   - Go to [Google AI Studio](https://aistudio.google.com)
   - Sign in with Google account
   - Click "Get API Key" in left panel
   - Choose "Create API key in new project" (recommended for new users)
   - Copy and store the generated key securely

2. **ElevenLabs Setup**:
   - Sign up at [ElevenLabs](https://elevenlabs.io)
   - Navigate to Profile → API Keys
   - Generate new API key for the project

**Security Best Practices**:
- Never commit `.env` files to version control
- Use `python-dotenv` to load environment variables
- Validate API keys on application startup
- Implement proper error handling for authentication failures

### Hackathon Submission Requirements

The application must support:
1. **Video Demo Creation**: Built-in screen recording or clear demo pathways
2. **Public Deployment**: Streamlit Cloud deployment configuration
3. **Gemini Integration Showcase**: Clear demonstration of Gemini 2.5 Flash Image features
4. **API Rate Limiting**: Handle 20 images/minute and 200 requests/day limits

### Streamlit-Specific Guidelines

- Use `st.session_state` for persistent data across interactions
- Implement `st.cache_data` for expensive operations
- Use `st.columns` and `st.container` for responsive layouts
- Leverage `st.audio` for voice playback and `st.file_uploader` for image uploads
- Implement real-time updates with `st.rerun()` for voice processing feedback

### Testing Strategy

- Unit tests for individual modules (voice, AI, image processing)
- Integration tests for API connections
- Streamlit app testing using `streamlit-testing`
- Mock external APIs during development and testing

### Development Workflow

1. Start with basic Streamlit UI structure
2. Implement voice recording and transcription
3. Integrate Gemini image processing
4. Build theme-aware prompt engineering
5. Add advanced image editing features
6. Optimize for hackathon demo requirements

### Reusable Code Patterns

**Image Generation Helper Function**:
```python
def generate_and_save_image(prompt, filename, input_images=None):
    """
    Generate and save image with error handling
    
    Args:
        prompt (str): Description or editing instruction
        filename (str): Output filename 
        input_images (list): Optional list of PIL Images for composition
    
    Returns:
        tuple: (success: bool, image_path: str, error: str)
    """
    try:
        contents = [prompt]
        if input_images:
            contents.extend(input_images)
            
        response = client.models.generate_content(
            model="gemini-2.5-flash-image-preview",
            contents=contents
        )
        
        for part in response.candidates[0].content.parts:
            if part.inline_data is not None:
                image = Image.open(BytesIO(part.inline_data.data))
                filepath = f"images/{filename}"
                image.save(filepath)
                return True, filepath, None
                
    except Exception as e:
        return False, None, str(e)
    
    return False, None, "No image generated"
```

**Voice Command Processing Pattern**:
```python
def process_voice_command(audio_data, current_image=None):
    """
    Convert voice command to image editing prompt
    
    Args:
        audio_data: Audio from voice input
        current_image: PIL Image for editing (optional)
    
    Returns:
        str: Formatted prompt for Gemini
    """
    # 1. Transcribe voice to text using ElevenLabs
    # 2. Analyze command intent (generate new vs edit existing)
    # 3. Apply prompt engineering templates
    # 4. Return optimized prompt for Gemini
    pass
```

**Streamlit Session State Management**:
```python
# Initialize session state for image editing workflow
if 'current_image' not in st.session_state:
    st.session_state.current_image = None
if 'editing_history' not in st.session_state:
    st.session_state.editing_history = []
if 'voice_commands' not in st.session_state:
    st.session_state.voice_commands = []
```

### Performance Considerations

- Implement async operations where possible
- Cache API responses appropriately
- Optimize image processing for web display
- Handle large image uploads efficiently
- Implement progress indicators for long-running operations