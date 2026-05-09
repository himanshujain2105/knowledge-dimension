import xml.etree.ElementTree as ET
try:
    tree = ET.parse('theme.xml')
    print("XML is well-formed")
except Exception as e:
    print(f"Error: {e}")
