import re
with open("theme.xml", "r") as f:
    content = f.read()

match = re.search(r'<b:skin version=\'[^\']+\'><!\[CDATA\[(.*?)\]\]></b:skin>', content, re.DOTALL)
if match:
    skin = match.group(1)

    parts = skin.split('/*!************************************************')
    if len(parts) > 1:
        css_body = parts[1]

        lines = css_body.split('\n')
        for i, line in enumerate(lines):
            if 'pre {' in line or 'pre{' in line or 'pre,' in line or 'code' in line or 'code{' in line:
                # check if there's any pre/code styling blocks
                print(f"Line {i}: {line}")
                for j in range(i+1, min(i+15, len(lines))):
                    print(f"   Line {j}: {lines[j]}")
                    if '}' in lines[j]:
                        break
