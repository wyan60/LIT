"""Public-safe minimal reproduction helper (no source data embedded).
Use the restricted ZIP's run_pilot.py for the full executed rubric and source reconciliation.
Requires playwright, a local Chromium executable and the original authorized M06 HTML.
Usage: python offline_m06_probe.py M06.html /usr/bin/chromium > private_results.json
Outputs may contain restricted data; do not publish the result.
"""
import sys, json
from pathlib import Path
from playwright.sync_api import sync_playwright

def probe(html_path, executable):
    out = []
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=executable, headless=True, args=["--no-sandbox"])
        page = browser.new_page(offline=True)
        page.set_content(Path(html_path).read_text(encoding="utf-8"))
        buttons = page.locator("[data-faq]")
        assert buttons.count() == 6
        for i in range(buttons.count()):
            button = buttons.nth(i)
            prompt = button.inner_text().split(". ", 1)[-1]
            button.click()
            click_result = page.evaluate("window.__lastAnswer")
            page.locator("#question").fill(prompt)
            page.locator("#ask").click()
            text_result = page.evaluate("window.__lastAnswer")
            out.append({"prompt": prompt, "faq_kind": click_result["kind"],
                        "free_text_kind": text_result["kind"],
                        "route_equal": click_result["kind"] == text_result["kind"]})
        browser.close()
    return out

if __name__ == "__main__":
    print(json.dumps(probe(sys.argv[1], sys.argv[2]), ensure_ascii=False, indent=2))
