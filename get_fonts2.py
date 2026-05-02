import re
with open("theme.xml", "r") as f:
    content = f.read()

# I want to find the <Variable type="font"...> definitions to see where fonts are defined
lines = content.split('\n')
for i, line in enumerate(lines):
    if '<Variable' in line and 'type="font"' in line:
        print(f"Line {i}: {line.strip()}")
