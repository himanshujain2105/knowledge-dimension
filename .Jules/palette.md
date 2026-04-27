
## 2024-05-18 - Adding ARIA labels to Blogger `b:include` icon buttons
**Learning:** In Blogger themes (theme.xml), `<b:include>` tags acting as buttons (e.g., those with `button: true`) can accept `ariaLabel` values directly within their JSON-like data attribute dictionary (e.g., `data='{ button: true, ariaLabel: "Menu", iconClass: "..." }'`) to improve accessibility for icon-only buttons.
**Action:** When adding accessibility properties to Blogger theme components, always inspect the data dictionary format to apply `ariaLabel` properties securely without breaking XML structure.
