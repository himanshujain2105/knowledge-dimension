## 2024-03-16 - Prevent Redundant Screen Reader Announcements
**Learning:** When decorative images or images wrapped in an anchor tag that already possess a localized title (e.g., `expr:title`) lack an `alt` attribute, screen readers might announce confusing or redundant information.
**Action:** Always set `alt=''` on the `<img>` tag in these cases to prevent redundant screen reader announcements and improve accessibility.
