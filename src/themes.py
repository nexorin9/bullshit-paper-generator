"""
Theme customization module for paper appearance.
Supports predefined color schemes and custom theme configuration.
"""

from typing import Dict, List, Optional, Any

# Predefined color themes
THEMES = {
    "default": {
        "name": "Default",
        "primary_color": "#6366f1",
        "secondary_color": "#475569",
        "accent_color": "#d946ef",
        "background_gradient_start": "#667eea",
        "background_gradient_end": "#764ba2",
        "text_color": "#1f2937",
        "card_background": "#ffffff",
        "border_radius": "15px",
        "font_family": "'Segoe UI', Tahoma, Geneva, Verdana, sans-serif",
    },
    "dark": {
        "name": "Dark Mode",
        "primary_color": "#8b5cf6",
        "secondary_color": "#9ca3af",
        "accent_color": "#ec4899",
        "background_gradient_start": "#1e293b",
        "background_gradient_end": "#0f172a",
        "text_color": "#e5e7eb",
        "card_background": "#1f2937",
        "border_radius": "15px",
        "font_family": "'Segoe UI', Tahoma, Geneva, Verdana, sans-serif",
    },
    "light": {
        "name": "Light Mode",
        "primary_color": "#0ea5e9",
        "secondary_color": "#64748b",
        "accent_color": "#14b8a6",
        "background_gradient_start": "#f0f9ff",
        "background_gradient_end": "#e0f2fe",
        "text_color": "#334155",
        "card_background": "#ffffff",
        "border_radius": "12px",
        "font_family": "'Georgia', serif",
    },
    "academic": {
        "name": "Academic Formal",
        "primary_color": "#1e3a8a",
        "secondary_color": "#4b5563",
        "accent_color": "#7030a0",
        "background_gradient_start": "#ffffff",
        "background_gradient_end": "#f5f5f5",
        "text_color": "#2c3e50",
        "card_background": "#fafafa",
        "border_radius": "4px",
        "font_family": "'Times New Roman', Times, serif",
    },
    "modern": {
        "name": "Modern Minimalist",
        "primary_color": "#0f172a",
        "secondary_color": "#6b7280",
        "accent_color": "#3b82f6",
        "background_gradient_start": "#ffffff",
        "background_gradient_end": "#f3f4f6",
        "text_color": "#111827",
        "card_background": "#ffffff",
        "border_radius": "8px",
        "font_family": "'Helvetica Neue', Helvetica, Arial, sans-serif",
    },
    "vibrant": {
        "name": "Vibrant Colors",
        "primary_color": "#f59e0b",
        "secondary_color": "#10b981",
        "accent_color": "#ef4444",
        "background_gradient_start": "#fef3c7",
        "background_gradient_end": "#d1fae5",
        "text_color": "#1e293b",
        "card_background": "#ffffff",
        "border_radius": "10px",
        "font_family": "'Verdana', sans-serif",
    },
    "elegant": {
        "name": "Elegant Style",
        "primary_color": "#7030a0",
        "secondary_color": "#524f4d",
        "accent_color": "#c60c30",
        "background_gradient_start": "#fdfbf7",
        "background_gradient_end": "#f5ebe0",
        "text_color": "#3b3729",
        "card_background": "#fffdf5",
        "border_radius": "18px",
        "font_family": "'Georgia', serif",
    },
    "cyberpunk": {
        "name": "Cyberpunk",
        "primary_color": "#00ffff",
        "secondary_color": "#ff00ff",
        "accent_color": "#7000ff",
        "background_gradient_start": "#0a0a1a",
        "background_gradient_end": "#1a0a2a",
        "text_color": "#ffffff",
        "card_background": "rgba(16, 24, 39, 0.8)",
        "border_radius": "0px",
        "font_family": "'Courier New', Courier, monospace",
    },
}

# Alternative font families
FONTS = {
    "serif": "'Georgia', serif",
    "sans_serif": "'Segoe UI', Tahoma, Geneva, Verdana, sans-serif",
    "monospace": "'Courier New', Courier, monospace",
    "modern": "'Helvetica Neue', Helvetica, Arial, sans-serif",
}

# Layout options
LAYOUT_OPTIONS = {
    "standard": {"column_count": 1, "max_width": "800px"},
    "wide": {"column_count": 1, "max_width": "1200px"},
    "narrow": {"column_count": 1, "max_width": "600px"},
}


def get_theme(theme_name: str) -> Optional[Dict[str, Any]]:
    """
    Get theme configuration by name.

    Args:
        theme_name: Name of the theme (e.g., 'default', 'dark', 'light')

    Returns:
        Theme dictionary or None if not found
    """
    return THEMES.get(theme_name.lower())


def get_all_themes() -> List[Dict[str, Any]]:
    """
    Get all available themes.

    Returns:
        List of theme dictionaries with name and key
    """
    themes = []
    for key, config in THEMES.items():
        themes.append({
            "key": key,
            **config
        })
    return themes


def get_theme_css(theme: Dict[str, Any]) -> str:
    """
    Generate CSS variables string from theme configuration.

    Args:
        theme: Theme dictionary

    Returns:
        CSS variable string
    """
    css_vars = []
    for key, value in theme.items():
        # Convert snake_case to --kebab-case
        css_var_name = f"--theme-{key.replace('_', '-').replace('-', ' ').title().replace(' ', '-')}"
        if key == "background_gradient_start":
            css_var_name = "--theme-bg-start"
        elif key == "background_gradient_end":
            css_var_name = "--theme-bg-end"
        elif key == "primary_color":
            css_var_name = "--theme-primary"
        elif key == "secondary_color":
            css_var_name = "--theme-secondary"
        elif key == "accent_color":
            css_var_name = "--theme-accent"
        elif key == "text_color":
            css_var_name = "--theme-text"
        elif key == "card_background":
            css_var_name = "--theme-card-bg"

        if css_var_name in ["--theme-primary", "--theme-secondary", "--theme-accent",
                            "--theme-text", "--theme-card-bg"]:
            css_vars.append(f"{css_var_name}: {value};")

    return "\n".join(css_vars)


def create_custom_theme(
    name: str,
    primary_color: str = "#6366f1",
    secondary_color: str = "#475569",
    accent_color: str = "#d946ef",
    background_start: str = "#667eea",
    background_end: str = "#764ba2",
    text_color: str = "#1f2937",
    card_background: str = "#ffffff"
) -> Dict[str, Any]:
    """
    Create a custom theme with specified colors.

    Args:
        name: Theme name
        primary_color: Primary accent color
        secondary_color: Secondary text/color
        accent_color: Highlight/accent color
        background_start: Gradient start color
        background_end: Gradient end color
        text_color: Main text color
        card_background: Card/container background

    Returns:
        Custom theme dictionary
    """
    return {
        "name": name,
        "primary_color": primary_color,
        "secondary_color": secondary_color,
        "accent_color": accent_color,
        "background_gradient_start": background_start,
        "background_gradient_end": background_end,
        "text_color": text_color,
        "card_background": card_background,
        "border_radius": "12px",
        "font_family": "'Segoe UI', Tahoma, Geneva, Verdana, sans-serif",
    }


def validate_theme(theme: Dict[str, Any]) -> bool:
    """
    Validate that a theme has all required properties.

    Args:
        theme: Theme dictionary to validate

    Returns:
        True if valid, False otherwise
    """
    required_fields = [
        "name", "primary_color", "secondary_color", "accent_color",
        "background_gradient_start", "background_gradient_end",
        "text_color", "card_background"
    ]
    return all(field in theme for field in required_fields)


def merge_theme_defaults(theme: Dict[str, Any]) -> Dict[str, Any]:
    """
    Merge a partial theme with default values.

    Args:
        theme: Partial theme configuration

    Returns:
        Complete theme with defaults filled in
    """
    default = THEMES.get("default", {})
    result = {}
    for key in default:
        result[key] = theme.get(key, default[key])
    return result


# Theme mapping for PDF rendering
PDF_THEME_MAP = {
    "primary_color": "text_color",
    "background_gradient_start": "bg_color",
}
