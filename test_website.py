from pathlib import Path
from playwright.sync_api import sync_playwright, expect
root = Path(__file__).parent
out = root / "evidence"
out.mkdir(exist_ok=True)
with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width":1440,"height":1000})
    page.goto((root/"docs/index.html").as_uri())
    expect(page.locator("h1")).to_have_text("Jastin Ponce")
    expect(page.locator("#proyectos article")).to_have_count(4)
    expect(page.locator("#evidencia .metric")).to_have_text("11")
    page.screenshot(path=str(out/"portfolio-desktop.png"),full_page=True)
    page.get_by_role("link",name="English",exact=True).click()
    assert page.url.endswith("#english")
    page.set_viewport_size({"width":390,"height":844})
    page.goto((root/"docs/index.html").as_uri())
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
    page.screenshot(path=str(out/"portfolio-mobile.png"),full_page=True)
    browser.close()
print("Desktop and mobile portfolio validated.")
