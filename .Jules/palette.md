## 2024-04-18 - Blogger theme ARIA Labels
**Learning:** Icon-only buttons implemented using Blogger's `<b:include>` tags (like `menuIcon` and `backArrowIcon`) require explicit `ariaLabel` attributes within their `data` JSON-like dictionary configuration to be accessible. Since the dictionary uses single quotes, the `ariaLabel` value must be wrapped in XML-encoded quotes (`&quot;`).
**Action:** Next time I modify Blogger widget includes or icon buttons, I will check if they have accessible names and add `ariaLabel: &quot;Label&quot;` to their `data` attribute if missing.
