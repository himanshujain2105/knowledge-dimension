1. Use `replace_with_git_merge_diff` on `theme.xml` to inject the custom CSS block. The diff will be:
<<<<<<< SEARCH
body.collapsed-header.item-view .centered-top-container .blog-name{
margin-left:40px
}
}
]]></b:skin>
=======
body.collapsed-header.item-view .centered-top-container .blog-name{
margin-left:40px
}
}
pre {
  background: #282c34;
  color: #abb2bf;
  padding: 1em;
  border-radius: 4px;
  overflow-x: auto;
}
code {
  background: #282c34;
  color: #abb2bf;
  padding: 0.2em 0.4em;
  border-radius: 3px;
  font-family: 'Roboto Mono', monospace;
}
pre code {
  padding: 0;
  background: transparent;
}
]]></b:skin>
>>>>>>> REPLACE

2. Use `run_in_bash_session` with `git diff` to verify the CSS injection was applied correctly to `theme.xml`.

3. Use `run_in_bash_session` to create a Playwright script `verify.py` using:
```bash
cat << 'INNER_EOF' > verify.py
from playwright.sync_api import sync_playwright

def run_cuj(page):
    page.goto("file:///app/theme.xml")
    page.wait_for_timeout(500)
    page.screenshot(path="/home/jules/verification/screenshots/verification.png")
    page.wait_for_timeout(1000)

if __name__ == "__main__":
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(
            record_video_dir="/home/jules/verification/videos"
        )
        page = context.new_page()
        try:
            run_cuj(page)
        finally:
            context.close()
            browser.close()
INNER_EOF
```

4. Use `run_in_bash_session` to read the script with `cat verify.py` to confirm creation and contents.

5. Use `run_in_bash_session` to execute the script with `python3 verify.py`.

6. Use `read_media_file` to view the generated screenshot artifact at its absolute path `/home/jules/verification/screenshots/verification.png`.

7. Use `run_in_bash_session` to execute `python3 -c "import xml.etree.ElementTree as ET; ET.parse('theme.xml')"` to verify the XML syntax of `theme.xml`.

8. Complete pre-commit steps to ensure proper testing, verification, review, and reflection are done.

9. Submit the changes using the `submit` tool with branch name `educational-theme` and descriptive message.
