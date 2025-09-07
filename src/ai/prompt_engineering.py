"""
Advanced prompt engineering for website-aware image generation and editing
"""

from enum import Enum
from typing import Dict, Optional


class WebsiteTheme(Enum):
    """Supported website themes"""

    MINIMALIST = "minimalist"
    MODERN = "modern"
    VINTAGE = "vintage"
    PROFESSIONAL = "professional"
    CREATIVE = "creative"
    CORPORATE = "corporate"
    STARTUP = "startup"
    PORTFOLIO = "portfolio"
    ECOMMERCE = "e-commerce"
    BLOG = "blog"
    RESTAURANT = "restaurant"
    TRAVEL = "travel"
    TECHNOLOGY = "technology"
    HEALTHCARE = "healthcare"
    EDUCATION = "education"


class ImageCategory(Enum):
    """Website image categories"""

    HERO = "hero"
    PRODUCT_SHOWCASE = "product_showcase"
    BACKGROUND = "background"
    CONTENT_SUPPORT = "content_support"
    LOGO_BRANDING = "logo_branding"
    TESTIMONIAL = "testimonial"
    TEAM_PHOTO = "team_photo"
    GALLERY = "gallery"


class PromptEngineer:
    """Advanced prompt engineering for website-themed image generation"""

    CAMERA_CONTROLS = {
        "wide_angle": "Wide angle shot",
        "macro": "Macro shot",
        "low_angle": "Low angle shot",
        "birds_eye": "Bird's eye view",
        "portrait_lens": "85mm portrait lens",
        "dutch_angle": "Dutch angle",
    }

    LIGHTING_MOODS = {
        "golden_hour": "Golden hour lighting, warm sunlight",
        "dramatic": "Dramatic lighting, strong contrast",
        "soft_natural": "Soft natural light, gentle illumination",
        "studio": "Studio lighting, clean professional setup",
        "backlit": "Backlit, light from behind subject",
        "moody": "Moody atmospheric lighting",
    }

    STYLE_DIRECTIONS = {
        "minimalist": "Minimalist style, clean lines, simple composition",
        "vintage": "Vintage aesthetic, nostalgic, weathered elements",
        "industrial": "Industrial design, raw materials, exposed elements",
        "scandinavian": "Scandinavian style, light woods, cozy textures",
        "art_deco": "Art deco, geometric patterns, metallic accents",
        "modern": "Modern contemporary style, sleek surfaces",
    }

    @classmethod
    def get_theme_characteristics(cls, theme: WebsiteTheme) -> Dict[str, str]:
        """Get visual characteristics for a website theme"""
        theme_map = {
            WebsiteTheme.MINIMALIST: {
                "colors": "white, light gray, soft pastels",
                "style": "clean lines, negative space, simple forms",
                "mood": "calm, uncluttered, zen-like",
            },
            WebsiteTheme.MODERN: {
                "colors": "bold colors, high contrast, black and white",
                "style": "geometric shapes, sleek surfaces, contemporary",
                "mood": "sophisticated, cutting-edge, dynamic",
            },
            WebsiteTheme.VINTAGE: {
                "colors": "sepia tones, muted colors, warm browns",
                "style": "ornate details, weathered textures, classic fonts",
                "mood": "nostalgic, authentic, timeless",
            },
            WebsiteTheme.PROFESSIONAL: {
                "colors": "navy blue, charcoal gray, clean white",
                "style": "structured layouts, formal elements, polished",
                "mood": "trustworthy, competent, reliable",
            },
            WebsiteTheme.CREATIVE: {
                "colors": "vibrant colors, artistic gradients, bold contrasts",
                "style": "artistic elements, creative composition, unique angles",
                "mood": "inspiring, innovative, expressive",
            },
            WebsiteTheme.CORPORATE: {
                "colors": "corporate blue, professional gray, pristine white",
                "style": "formal structure, executive aesthetic, premium materials",
                "mood": "authoritative, established, premium",
            },
            WebsiteTheme.STARTUP: {
                "colors": "energetic colors, tech blues, modern gradients",
                "style": "fresh design, innovative layouts, tech-forward",
                "mood": "energetic, disruptive, forward-thinking",
            },
            WebsiteTheme.PORTFOLIO: {
                "colors": "sophisticated palette, artistic tones, balanced contrast",
                "style": "gallery-like presentation, artistic framing, showcase quality",
                "mood": "artistic, professional, curated",
            },
            WebsiteTheme.ECOMMERCE: {
                "colors": "product-focused colors, clean backgrounds, trust-building tones",
                "style": "product-centric design, clear visibility, commercial quality",
                "mood": "trustworthy, product-focused, conversion-optimized",
            },
            WebsiteTheme.RESTAURANT: {
                "colors": "appetizing colors, warm tones, rich textures",
                "style": "food-focused imagery, ambient lighting, culinary aesthetic",
                "mood": "appetizing, warm, inviting",
            },
        }

        return theme_map.get(
            theme,
            {
                "colors": "balanced color palette",
                "style": "professional design",
                "mood": "engaging, appropriate",
            },
        )

    @classmethod
    def create_website_image_prompt(
        cls,
        subject: str,
        theme: WebsiteTheme,
        category: ImageCategory,
        camera_control: Optional[str] = None,
        lighting: Optional[str] = None,
        additional_specs: Optional[str] = None,
    ) -> str:
        """
        Create optimized prompt for website image generation

        Args:
            subject: Main subject of the image
            theme: Website theme
            category: Image category (hero, product, etc.)
            camera_control: Optional camera control
            lighting: Optional lighting specification
            additional_specs: Additional specifications

        Returns:
            Optimized prompt string
        """
        theme_chars = cls.get_theme_characteristics(theme)

        # Base prompt construction
        prompt_parts = []

        # Add camera control
        if camera_control and camera_control in cls.CAMERA_CONTROLS:
            prompt_parts.append(cls.CAMERA_CONTROLS[camera_control])

        # Add subject
        prompt_parts.append(f"of {subject}")

        # Add category-specific requirements
        category_specs = cls._get_category_specifications(category)
        if category_specs:
            prompt_parts.append(category_specs)

        # Add theme characteristics
        prompt_parts.append(f"{theme_chars['style']}")
        prompt_parts.append(f"color palette: {theme_chars['colors']}")

        # Add lighting
        if lighting and lighting in cls.LIGHTING_MOODS:
            prompt_parts.append(cls.LIGHTING_MOODS[lighting])

        # Add mood
        prompt_parts.append(f"{theme_chars['mood']} atmosphere")

        # Add website quality specifications
        prompt_parts.append("professional web design quality, high resolution")

        # Add additional specifications
        if additional_specs:
            prompt_parts.append(additional_specs)

        return ", ".join(prompt_parts)

    @classmethod
    def _get_category_specifications(cls, category: ImageCategory) -> str:
        """Get category-specific prompt specifications"""
        category_specs = {
            ImageCategory.HERO: "engaging hero image, brand-aligned, attention-grabbing composition",
            ImageCategory.PRODUCT_SHOWCASE: "clean background, optimal lighting, detailed product focus, e-commerce ready",
            ImageCategory.BACKGROUND: "subtle background element, non-distracting, theme-consistent texture",
            ImageCategory.CONTENT_SUPPORT: "complementary imagery, story-enhancing, cohesive with content",
            ImageCategory.LOGO_BRANDING: "brand-focused, memorable visual identity, scalable design",
            ImageCategory.TESTIMONIAL: "trustworthy presentation, professional headshot quality",
            ImageCategory.TEAM_PHOTO: "professional team photography, engaging group composition",
            ImageCategory.GALLERY: "gallery-worthy presentation, artistic composition, portfolio quality",
        }

        return category_specs.get(category, "professional web imagery")

    @classmethod
    def create_voice_to_prompt(cls, voice_command: str, context: Dict) -> str:
        """
        Convert voice command to optimized image generation prompt

        Args:
            voice_command: Natural language voice command
            context: Context information (theme, category, etc.)

        Returns:
            Optimized prompt for image generation
        """
        # Extract key elements from voice command
        command_lower = voice_command.lower()

        # Determine intent (generate new vs edit existing)
        if any(
            word in command_lower
            for word in ["edit", "change", "modify", "adjust", "fix"]
        ):
            return cls._create_editing_prompt(voice_command, context)
        else:
            return cls._create_generation_prompt(voice_command, context)

    @classmethod
    def _create_generation_prompt(cls, voice_command: str, context: Dict) -> str:
        """Create prompt for new image generation from voice"""
        theme = context.get("theme", WebsiteTheme.MODERN)
        category = context.get("category", ImageCategory.CONTENT_SUPPORT)

        # Basic extraction of subject from voice command
        # This could be enhanced with NLP in the future
        subject = voice_command

        return cls.create_website_image_prompt(
            subject=subject, theme=theme, category=category
        )

    @classmethod
    def _create_editing_prompt(cls, voice_command: str, context: Dict) -> str:
        """Create prompt for image editing from voice"""
        theme = context.get("theme", WebsiteTheme.MODERN)
        theme_chars = cls.get_theme_characteristics(theme)

        # Format editing instruction with theme awareness
        editing_prompt = f"Edit this image: {voice_command}. "
        editing_prompt += (
            f"Maintain {theme_chars['style']} and {theme_chars['mood']} aesthetic. "
        )
        editing_prompt += (
            f"Keep color palette consistent with {theme_chars['colors']}. "
        )
        editing_prompt += "Professional web design quality."

        return editing_prompt

    @classmethod
    def create_style_transfer_prompt(
        cls, target_style: WebsiteTheme, preserve_structure: bool = True
    ) -> str:
        """Create prompt for style transfer while maintaining structure"""
        target_chars = cls.get_theme_characteristics(target_style)

        prompt = f"Transform this image to {target_style.value} style: "
        prompt += f"{target_chars['style']}, "
        prompt += f"color palette: {target_chars['colors']}, "
        prompt += f"{target_chars['mood']} atmosphere"

        if preserve_structure:
            prompt += ", maintaining original composition and structure"

        return prompt

    @classmethod
    def create_character_consistency_prompt(
        cls, character_description: str, new_context: str, theme: WebsiteTheme
    ) -> str:
        """Create prompt for maintaining character consistency"""
        theme_chars = cls.get_theme_characteristics(theme)

        prompt = f"Show this exact {character_description} in {new_context}, "
        prompt += (
            "maintaining identical appearance, features, and visual characteristics. "
        )
        prompt += f"Style: {theme_chars['style']}, "
        prompt += f"mood: {theme_chars['mood']}, "
        prompt += "professional web design quality"

        return prompt

