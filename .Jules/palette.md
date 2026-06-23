## 2024-05-14 - Blogger Embedded Videos Accessibility
**Learning:** Blogger themes often use raw `<object>` tags for embedded videos which lack accessibility labels, causing screen readers to announce them opaquely. The titles are usually found in surrounding `<p>` tags.
**Action:** Always map contextual textual clues to inject `aria-label`s on `<object>` and `<iframe>` elements to restore screen reader context.
