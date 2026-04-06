## 2024-05-18 - Fallback for ARIA labels in Blogger themes
**Learning:** When adding `aria-label` attributes for accessibility in Blogger themes, `data:messages.*` variables are preferred for localization. However, some common labels (like "Back" or "Menu") might not be available in the theme's dictionary.
**Action:** When a suitable `data:messages.*` variable cannot be found via `grep`, fallback to clear, hardcoded strings (e.g., `ariaLabel: "Menu"`) instead of using an inaccurate variable that worsens the screen reader experience.
