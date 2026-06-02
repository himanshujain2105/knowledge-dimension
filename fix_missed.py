from bs4 import BeautifulSoup
import re

with open('theme.xml', 'r', encoding='utf-8') as f:
    content = f.read()

soup = BeautifulSoup(content, 'html.parser')

for tag in soup.find_all(['p', 'div', 'span']):
    text = tag.get_text(strip=True)
    if 'Video' in text and 'Corporate world' not in text:
        # Avoid targeting the parent container if it has other structural tags
        if not tag.find(['p', 'div']):
            tag.name = 'h3'
            # Cleanup internal spans holding styles in the h3 text
            for child in tag.find_all('span'):
                child.unwrap()

output = str(soup)
output = output.replace("&family=", "&amp;family=").replace("&display=", "&amp;display=")

# Remove any accidental nested h3s (e.g. if a wrapper and an inner tag both converted)
# Using regex to clean it up safely in HTML representation.
output = re.sub(r'<h3>\s*<h3[^>]*>(.*?)</h3>\s*</h3>', r'<h3>\1</h3>', output, flags=re.DOTALL)

with open('theme.xml', 'w', encoding='utf-8') as f:
    f.write(output)

print("Applied fix.")
