## 2024-05-24 - Redundant screen reader announcements for decorative images in anchor tags
**Learning:** Decorative images inside an anchor tag that already possess a localized title (`expr:title`) will be announced redundantly by screen readers if their `alt` attribute is missing.
**Action:** Always set `alt=''` on decorative images, especially when wrapped in anchor tags that have their own `title` or `aria-label`.
