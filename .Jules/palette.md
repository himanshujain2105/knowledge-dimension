## 2026-04-05 - ARIA Labels in Blogger Include Tags
**Learning:** In Blogger themes, `<b:include>` tags acting as buttons accept `ariaLabel` inside their JSON-like data attribute, using proper XML entities for quotes (e.g. `&quot;Menu&quot;`).
**Action:** Always check the data attribute of `<b:include>` tags for icon-only buttons to add `ariaLabel`.
