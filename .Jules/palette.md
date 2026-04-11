## 2024-05-24 - Add ARIA Labels via JSON-like Attributes
**Learning:** In Blogger themes (theme.xml), when a component acts as an icon-only button (e.g., `<b:include name='backArrowIcon' data='{ button: true }'>`), standard HTML `aria-label` attributes cannot be added directly to the tag. Instead, the ARIA label must be injected as `ariaLabel: &quot;Label text&quot;` inside the JSON-like `data` attribute dictionary.
**Action:** Always check the `data` attribute on `<b:include>` tags for missing accessibility labels and ensure quotes are XML-encoded as `&quot;`.
