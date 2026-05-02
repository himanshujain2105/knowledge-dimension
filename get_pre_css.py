import re
with open("theme.xml", "r") as f:
    content = f.read()

# Extract skin content
match = re.search(r'<b:skin version=\'[^\']+\'><!\[CDATA\[(.*?)\]\]></b:skin>', content, re.DOTALL)
if match:
    skin = match.group(1)

    # look for 'pre ' or 'pre{' or 'pre,'
    lines = skin.split('\n')
    found = False
    for i, line in enumerate(lines):
        if re.search(r'\b(pre|code)\b', line):
            print(f"Line {i}: {line}")
            found = True
