## 2024-05-24 - Accessibility for Video Embeds
**Learning:** Blogger `<object>` embeds for video content lack inherent semantic context for screen readers. Extracting adjacent title text and injecting it as `aria-label`s on the `<object>` tag restores this lost context.
**Action:** Always scan custom `<object>` media elements for missing `aria-label`s and dynamically map surrounding textual titles to them to ensure accessible navigation.
