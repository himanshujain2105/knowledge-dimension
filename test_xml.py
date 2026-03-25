import xml.etree.ElementTree as ET
import sys

try:
    ET.parse('theme.xml')
    print("XML is valid.")
except ET.ParseError as e:
    print(f"XML Parse Error: {e}")
    sys.exit(1)
