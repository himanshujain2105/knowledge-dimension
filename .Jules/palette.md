## 2024-05-23 - Add ARIA labels to icon-only buttons in Blogger Theme
**Learning:** Blogger theme `<b:include>` tags acting as icon-only buttons (like `menuIcon` and `backArrowIcon`) lack accessibility labels by default, reducing screen reader accessibility.
**Action:** Always verify if `button: true` is passed to icon components in Blogger and add `ariaLabel` to the data dictionary with properly XML-encoded strings (e.g., `&quot;Menu&quot;`) when localized `data:messages` aren't available.
