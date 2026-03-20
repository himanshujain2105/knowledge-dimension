## 2026-03-20 - Prevent Redundant Screen Reader Announcements
**Learning:** Decorative images inside an anchor tag that already possess a localized title (e.g., `expr:title`) need an empty `alt=''` attribute on the `<img>` tag to prevent redundant and confusing screen reader announcements.
**Action:** Always add `alt=''` to images inside anchors if the anchor itself provides sufficient context via a title or aria-label, rather than leaving the alt attribute off.
