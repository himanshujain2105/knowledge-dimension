## 2024-05-24 - Customize Blog Theme for Educational Site

**Learning:** When customizing Blogger themes for an educational aesthetic, modifying core CSS variables like `keycolor` and `body.link.color` effectively changes the primary brand color throughout the site. In this case, Navy/Indigo (`#1a237e`) was applied. Additionally, updating font `<Variable>` tags (e.g., `blog.title.font`, `posts.title.font`) to 'Playfair Display, serif' brings an academic, traditional feel to the typography. Finally, it's crucial to ensure that UI enhancements include corresponding accessibility (e.g., `ariaLabel`) and security (e.g., `rel='noopener noreferrer'`) improvements for a complete UX upgrade.

**Action:**
1. Updated `keycolor` and `body.link.color` in `theme.xml` to `#1a237e`.
2. Changed `blog.title.font`, `posts.title.font`, and `posts.stream.title.font` in `theme.xml` to use the 'Playfair Display' serif font with explicit string values.
3. Added `ariaLabel` attributes to icon-only buttons (`backArrowIcon`, `menuIcon`, `sidebar-back`) in `theme.xml`.
4. Added `rel='noopener noreferrer'` to the feed link in `theme.xml` to prevent tabnabbing.
