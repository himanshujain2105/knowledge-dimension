import xml.etree.ElementTree as ET

def test_xml():
    try:
        ET.parse('theme.xml')
        print("XML parsing successful!")
    except Exception as e:
        print(f"XML parsing failed: {e}")

if __name__ == "__main__":
    test_xml()
