## 2024-05-24 - Accessibility for Blogger `<b:include>` buttons
**Learning:** In Blogger themes (theme.xml), `<b:include>` tags acting as buttons (e.g., with `button: true`) can accept `ariaLabel` values within their JSON-like data attribute dictionary (e.g., `data='{ button: true, ariaLabel: "Menu" }'`) to improve accessibility for icon-only buttons.
**Action:** Always add `ariaLabel` to the data dictionary for icon-only `<b:include>` buttons in Blogger themes to ensure screen readers can properly announce them. Ensure quotes inside the data attribute are properly XML-encoded as `&quot;`.
