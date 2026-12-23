from pathlib import Path
from xml.etree import ElementTree

HEADER = (Path(__file__).parent / "sitemap_header.txt").read_text()


def sitemap(addresses):
    root = ElementTree.Element("urlset", xmlns="http://www.sitemaps.org/schemas/sitemap/0.9")
    for address in addresses:
        ElementTree.SubElement(ElementTree.SubElement(root, "url"), "loc").text = address
    return HEADER + ElementTree.tostring(root, encoding="unicode")
