import re
with open("theme.xml", "r") as f:
    content = f.read()

match = re.search(r'<b:includable id=\'video.*?\'(.*?)<\/b:includable>', content, re.DOTALL)
if match:
    print(match.group(0)[:500])
else:
    print("No video includable found.")
