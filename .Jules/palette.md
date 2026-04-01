## 2026-04-01 - Add ARIA Labels to Blogger Includes
**Learning:** In Blogger themes (theme.xml), the `<b:include>` macro used for buttons (e.g., `button: true`) can accept an `ariaLabel` property within its JSON-like `data` dictionary to improve accessibility for icon-only buttons. The values must have properly XML-encoded quotes (`&quot;`).
**Action:** When working on Blogger themes, ensure that all icon-only `<b:include button: true>` macros have an `ariaLabel` added to their `data` attribute to ensure screen readers can announce them properly.
