from html.parser import HTMLParser
from pathlib import Path
import unittest
import re

ROOT = Path(__file__).parents[1] / "portfolio/frontend"


class AssetParser(HTMLParser):
    def __init__(self): super().__init__(); self.links=[]
    def handle_starttag(self, tag, attrs):
        for key, value in attrs:
            if key in ("href", "src") and value and not value.startswith(("#", "http:", "https:", "mailto:", "data:")):
                self.links.append(value)


class PortfolioAssetTests(unittest.TestCase):
    def test_local_html_references_exist(self):
        for page in ROOT.rglob("*.html"):
            parser=AssetParser(); parser.feed(page.read_text(encoding="utf-8"))
            for reference in parser.links:
                target=(page.parent/reference.split("#",1)[0]).resolve()
                self.assertTrue(target.exists(),f"{page}: missing {reference}")

    def test_stylesheets_have_no_external_font_or_resource_imports(self):
        content="\n".join(path.read_text(encoding="utf-8") for path in ROOT.rglob("*.css"))
        self.assertNotIn("@import url(",content)
        self.assertNotIn("http://",content)
        self.assertNotIn("https://",content)

    def test_homepage_contains_language_controls_and_pending_truth_fields(self):
        html=(ROOT/"index.html").read_text(encoding="utf-8")
        data=(ROOT/"data.js").read_text(encoding="utf-8")
        self.assertIn('class="lang-toggle"',html)
        self.assertIn('class="theme-toggle"',html)
        self.assertIn('education: ""',data)
        self.assertIn('spanishLevel: ""',data)
        self.assertIn('englishLevel: ""',data)
        self.assertIn('email: "jacobodejesuscastillopacheco@gmail.com"',data)
        hrefs=re.findall(r'href: "([^"]+)"',data)
        self.assertTrue(all(re.fullmatch(r'projects/[a-z0-9-]+\.html(?:#[a-z0-9-]+)?',href) for href in hrefs))
        for href in hrefs:
            path,_,fragment=href.partition('#')
            page=ROOT/path
            self.assertTrue(page.is_file(),f'missing portfolio project page: {page}')
            if fragment:
                self.assertIn(f'id="{fragment}"',page.read_text(encoding="utf-8"))


if __name__ == "__main__": unittest.main()
