## 2024-05-18 - Educational Theme Customization
**Learning:** Blogger theme fonts must use string keywords rather than purely numerical weights to prevent compiler issues. Colors for an academic look should leverage Navy/Indigo (#1a237e) and serif fonts like Playfair Display. Local previews of theme.xml just show unstyled XML.
**Action:** Use explicit font string definitions in `<Variable>` tags and rely on python-based XML parsing to verify structural integrity when making Blogger theme updates.
