
## $(date +%Y-%m-%d) - Adding ARIA labels to icon-only buttons in Blogger templates
**Learning:** Adding ARIA labels to icon-only buttons via the `data` dictionary in Blogger `<b:include>` tags is a valid and robust way to improve accessibility. The underlying `b:includable` can utilize these without breaking the template if the property is ignored. Also, ensure quotes are XML-encoded as `&quot;`.
**Action:** When working with Blogger themes, proactively add `ariaLabel: &quot;[Label]&quot;` to `b:include` components that represent icon-only interactive elements (like `menuIcon` or `backArrowIcon`) to ensure screen reader accessibility.
