## 2024-05-24 - Add alt attributes to decorative images
**Learning:** For decorative images, setting `alt=''` is crucial. This is particularly important when an image is wrapped in an anchor tag that already has a localized title (e.g., `expr:title`) or next to a text providing context, as it prevents screen readers from making redundant or confusing announcements.
**Action:** When working on images inside a link that has a text or title, add `alt=''` to the image.
