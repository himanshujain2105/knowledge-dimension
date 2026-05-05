## 2024-05-05 - Updated Theme to Educational Site

**Learning:** I learned how to modify the Blogger `theme.xml` to update the primary color scheme, inject a Google Font stylesheet link, update heading typography variables to a new font, modify a normalize CSS block to a different style, and improve accessibility by adding `aria-label` properties to icon-only buttons. The raw `theme.xml` viewing using Playwright generates an unstyled XML representation as expected.

**Action:** Modified `theme.xml` to replace the `#2196f3` primary color with the Navy/Indigo `#1a237e` in the constants section. Injected the Playfair Display and Roboto Mono `<link>` tag before the `</head>` tag. Updated `<pre>` and `<code>` blocks to have a dark background with Roboto Mono font. Updated the blog and posts title font variables to use Playfair Display. Finally, improved accessibility by adding `aria-label='Return'` to the `<a class='return_link'...>` element.
