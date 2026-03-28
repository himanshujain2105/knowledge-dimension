## 2026-03-28 - Educational Theme Customization
**Learning:** When customizing Blogger themes, ensuring proper font loading by directly updating the `<link>` tags with correct font weights (converting keywords like 'bold' to numeric weights e.g., '700') prevents browser font-synthesis issues and guarantees the design rendering as intended.
**Action:** Always verify that font family names and weights used in `<Variable>` definitions are explicitly requested in the theme's Google Fonts `<link>` tag, and clean up any unused font imports for performance.
