#!/usr/bin/env python3
"""
Demo preparation script for Nano Banana hackathon submission
"""

import os
from datetime import datetime


def create_demo_assets():
    """Create demo assets and documentation"""
    print("🎬 Preparing Nano Banana for hackathon demo...")

    # Create demo directory
    demo_dir = "demo"
    os.makedirs(demo_dir, exist_ok=True)

    # Create demo images directory
    demo_images_dir = os.path.join(demo_dir, "sample_images")
    os.makedirs(demo_images_dir, exist_ok=True)

    # Create demo documentation
    demo_guide = f"""# 🍌 Nano Banana - Demo Guide

## Quick Demo Script (2 minutes)

### 1. Introduction (15 seconds)
"Hi, I'm demonstrating Nano Banana - a voice-controlled image editing application built specifically for website creators using Gemini 2.5 Flash Image."

### 2. Voice Generation Demo (30 seconds)
1. Select "Modern" theme and "Hero Image" category
2. Use voice command: "Create a professional hero image with a laptop and coffee for a tech startup website"
3. Show the generated result with theme-appropriate styling

### 3. Conversational Editing Demo (30 seconds)
1. Upload or use generated image
2. Voice command: "Make the lighting warmer and add more dramatic shadows"
3. Show how the image is edited without starting over

### 4. Multi-Image Composition Demo (30 seconds)
1. Upload 2-3 sample images
2. Voice command: "Combine these into a cohesive banner for an e-commerce website"
3. Demonstrate intelligent blending

### 5. Website Theme Intelligence (15 seconds)
1. Show different themes (Minimalist, Corporate, Creative)
2. Demonstrate how the same prompt produces theme-appropriate results
3. Highlight the 15+ website themes available

## Key Features to Highlight

### 🎤 Voice-First Experience
- Natural language commands
- No need to learn complex image editing tools
- Conversational workflow

### 🧠 Gemini 2.5 Flash Image Advantages
- **Conversational Editing**: Edit through chat, don't start over
- **Character Consistency**: Same elements across different scenes  
- **Multi-Image Composition**: Intelligent blending of up to 3 images
- **Real-world Understanding**: Smart edits that make sense

### 🌐 Website Theme Intelligence
- 15+ professional website themes
- Context-aware prompt engineering
- Purpose-built for web creators

### 🚀 Technical Excellence
- Advanced prompt engineering
- Modular architecture
- Real-time voice processing
- Professional UI/UX

## Demo Environment Setup

1. **Pre-recorded Audio**: Have backup audio files ready
2. **Sample Images**: Use prepared sample images in demo/sample_images/
3. **API Keys**: Ensure both Gemini and ElevenLabs keys are working
4. **Network**: Test internet connectivity for API calls
5. **Backup Plan**: Have screenshots ready if live demo fails

## Hackathon Judging Criteria Alignment

### Innovation (40%)
- ✅ Voice-controlled image editing (unique approach)
- ✅ Website theme intelligence (novel application)
- ✅ Conversational workflow (innovative UX)

### Technical Execution (30%)
- ✅ Full working application
- ✅ Advanced Gemini 2.5 Flash Image features
- ✅ Robust error handling
- ✅ Professional code architecture

### Utility (20%)
- ✅ Solves real website creation challenges
- ✅ Saves time for content creators
- ✅ Accessible to non-designers

### Presentation (10%)
- ✅ Clear 2-minute demo
- ✅ Engaging storytelling
- ✅ Professional delivery

## Demo Day Checklist

### Pre-Demo (30 minutes before)
- [ ] Test API connections
- [ ] Verify microphone works
- [ ] Load sample images
- [ ] Practice demo script
- [ ] Check internet connection
- [ ] Prepare backup materials

### During Demo
- [ ] Speak clearly and at moderate pace
- [ ] Show, don't just tell
- [ ] Highlight Gemini 2.5 Flash Image features
- [ ] Demonstrate real-world utility
- [ ] Keep energy high and engaging

### Post-Demo
- [ ] Be ready for questions
- [ ] Highlight technical achievements
- [ ] Discuss potential commercial applications
- [ ] Share repository link if requested

## Sample Voice Commands for Demo

### Generation Commands
- "Create a modern hero image with a laptop and coffee for a tech startup"
- "Generate a minimalist background pattern for a portfolio website"
- "Make a professional product showcase image for an e-commerce site"

### Editing Commands
- "Make this image warmer and more inviting"
- "Change the background to a sunset gradient"
- "Add more contrast and make the colors more vibrant"

### Composition Commands
- "Blend these product photos into a cohesive banner"
- "Create a website header using these brand elements"
- "Combine these images into a professional gallery layout"

## Video Recording Tips

If recording for submission:
1. **Screen Recording**: Use OBS or similar for high quality
2. **Audio**: Clear microphone, minimal background noise
3. **Pacing**: Speak slower than normal for clarity
4. **Cuts**: Keep it tight, every second counts
5. **Call to Action**: End with clear next steps

---

Generated on {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
Built for Google AI Gemini API Developer Challenge
"""

    with open(os.path.join(demo_dir, "demo_guide.md"), "w") as f:
        f.write(demo_guide)

    # Create submission checklist
    submission_checklist = """# 🚀 Hackathon Submission Checklist

## Required Deliverables

### 1. Video Demo (2 minutes or less) ✅
- [ ] Recorded and edited
- [ ] Posted publicly (YouTube/Twitter)
- [ ] Direct link ready
- [ ] No login required for judges

### 2. Public Project Link ✅
- [ ] Live Streamlit app deployed
- [ ] Public GitHub repository
- [ ] Setup instructions in README
- [ ] No paywall or login required

### 3. Gemini Integration Writeup (max 200 words) ✅

**Draft:**
Nano Banana leverages Gemini 2.5 Flash Image's advanced capabilities to revolutionize website image creation through voice control. The application utilizes four key Gemini features that are central to its functionality:

**Conversational Editing** enables users to iteratively improve images through natural language commands without starting over, making complex edits accessible to non-designers. **Multi-Image Composition** intelligently blends up to three images for professional banners and layouts. **Character Consistency** maintains visual identity across different scenes and contexts, crucial for brand coherence. **High-fidelity text rendering** adds clear, readable text directly within images.

The application's advanced prompt engineering translates voice commands into optimized visual descriptions, incorporating website theme intelligence across 15+ professional styles. This creates context-aware imagery that aligns with specific website aesthetics - from minimalist portfolios to vibrant e-commerce sites.

By combining Gemini's image generation prowess with ElevenLabs voice processing, Nano Banana solves the real-world challenge of creating cohesive, professional website imagery quickly and intuitively. The result is a magical user experience that transforms how content creators approach visual design.

**Word Count: 173/200** ✅

## Technical Documentation

### Architecture Overview
- Modular Python architecture with clear separation of concerns
- Streamlit for responsive web interface  
- Advanced prompt engineering for website theme intelligence
- Lazy-loaded clients for optimal performance
- Comprehensive error handling and user feedback

### Key Innovations
1. **Voice-to-Visual Pipeline**: Seamless conversion of natural language to optimized image prompts
2. **Theme Intelligence**: Context-aware prompt engineering for 15+ website styles
3. **Conversational Workflow**: Iterative editing without restarting
4. **Professional UX**: Production-ready interface with real-time feedback

### Gemini API Usage
- Model: `gemini-2.5-flash-image-preview`
- Features: Conversational editing, multi-image composition, character consistency
- Rate limiting: Handles 20 images/minute, 200 requests/day gracefully
- Cost optimization: ~$0.039 per image with intelligent prompt engineering

## Deployment Readiness

### Streamlit Cloud Deployment ✅
- Environment variables configured
- Requirements.txt prepared
- Secrets management implemented
- One-click deployment ready

### Local Development ✅
- Complete setup documentation
- Test script validation
- Development workflow documented
- Debug mode available

## Final Review

- [ ] All code tested and working
- [ ] README.md comprehensive and clear
- [ ] Demo video compelling and within time limit
- [ ] Submission writeup under 200 words
- [ ] Public links accessible without authentication
- [ ] Repository clean and well-documented

**Status: Ready for Submission** ✅
"""

    with open(os.path.join(demo_dir, "submission_checklist.md"), "w") as f:
        f.write(submission_checklist)

    print("✅ Demo guide created")
    print("✅ Submission checklist created")
    print(f"✅ Demo assets prepared in {demo_dir}/ directory")

    # Create a simple deployment script
    deploy_script = """#!/bin/bash
# Nano Banana Deployment Script

echo "🍌 Deploying Nano Banana..."

# Check if .env exists
if [ ! -f .env ]; then
    echo "⚠️ .env file not found. Creating from template..."
    cp .env.example .env
    echo "🔧 Please edit .env file with your API keys:"
    echo "   - GEMINI_API_KEY (from https://aistudio.google.com)"
    echo "   - ELEVENLABS_API_KEY (from https://elevenlabs.io)"
    exit 1
fi

# Install dependencies
echo "📦 Installing dependencies..."
if command -v uv &> /dev/null; then
    uv sync
else
    pip install -r requirements.txt
fi

# Run tests
echo "🧪 Running tests..."
python test_setup.py

if [ $? -eq 0 ]; then
    echo "🚀 Starting Nano Banana..."
    if command -v uv &> /dev/null; then
        uv run streamlit run main.py
    else
        streamlit run main.py
    fi
else
    echo "❌ Tests failed. Please fix issues before deploying."
    exit 1
fi
"""

    with open("deploy.sh", "w") as f:
        f.write(deploy_script)

    # Make it executable
    os.chmod("deploy.sh", 0o755)

    print("✅ Deployment script created (deploy.sh)")
    print("\n🎉 Nano Banana is ready for hackathon demo!")
    print("\n📋 Next steps:")
    print("1. Copy .env.example to .env and add your API keys")
    print("2. Run: ./deploy.sh (or python test_setup.py to validate)")
    print("3. Create demo video following demo/demo_guide.md")
    print("4. Deploy to Streamlit Cloud for public access")
    print("5. Submit to hackathon with all required deliverables")


if __name__ == "__main__":
    create_demo_assets()

