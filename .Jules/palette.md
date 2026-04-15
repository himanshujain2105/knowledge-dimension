## 2024-04-15 - Customize Blog Theme for Educational Site

**Learning:** Educational sites often require an academic aesthetic, such as using a Navy/Indigo primary color scheme (#1a237e) for keys and links, and standard serif fonts like 'Playfair Display' for headings.

**Action:** Ensure that UI/UX customizations correctly target the appropriate variables (e.g., `keycolor`, `body.link.color`, `blog.title.font`, `posts.title.font`, `posts.stream.title.font`) in the `theme.xml` using exact valid string values rather than internal references that may cause compiler crashes.