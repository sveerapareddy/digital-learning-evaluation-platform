"""Run against the local Streamlit server. Save responsive screenshots for the README."""

from pathlib import Path
import json
import re
from playwright.sync_api import expect, sync_playwright

OUT = Path("outputs")
OUT.mkdir(exist_ok=True)
ROOT = "http://127.0.0.1:8501/"
expect.set_options(timeout=25000)


def click(page, text):
    page.get_by_text(text, exact=True).first.click()


def snapshot(page, name):
    page.locator('[data-testid="stMain"]').evaluate("el => el.scrollTop = 0")
    page.evaluate("document.fonts.ready")
    page.wait_for_function("""() => [...document.querySelectorAll('main img')].every(
        el => el.complete && el.naturalWidth > 0)""")
    page.mouse.move(1, 1)
    page.screenshot(path=OUT / f"{name}.png", animations="disabled")
    expect(page.locator('[data-testid="stException"]')).to_have_count(0)
    assert page.evaluate("""() => {
        const region = document.querySelector('[data-testid="stMain"]');
        return region && region.scrollWidth <= region.clientWidth + 2;
    }"""), "Horizontal overflow"


def download(page, caption):
    with page.expect_download(timeout=15000) as result:
        click(page, caption)
    return result.value.path().read_text(encoding="utf-8-sig")


def visible(page, text):
    expect(page.get_by_text(text, exact=False).first).to_be_visible()


def charts(page):
    expect(page.locator(".js-plotly-plot .main-svg").first).to_be_visible()


def select(page, index, name):
    page.locator('[data-testid="stSelectbox"]').nth(index).locator('[data-baseweb="select"]').click()
    page.get_by_role("option", name=name).first.click()


def preview(page):
    expect(page.locator("#area")).to_have_text("12 m²")
    page.locator("#length").press("ArrowLeft")
    expect(page.locator("#area")).to_have_text("10 m²")
    page.locator("#lang").click()
    visible(page, "ఒక తోట")


def answer(page):
    choices = page.locator('label[data-baseweb="radio"]')
    expect(choices).to_have_count(9)
    for i in range(3):
        option = choices.nth(i * 3)
        option.click(position={"x": 10, "y": 12})
        expect(option.locator("input")).to_be_checked()
    click(page, "Check my answers")


def check(page, mobile):
    visible(page, "Check my answers")
    expect(page.locator(".fb-cover img")).to_be_visible()
    snapshot(page, "mobile" if mobile else "overview")
    if mobile:
        return
    answer(page)
    visible(page, "Explore and practise")
    select(page, 0, "తెలుగు")
    visible(page, "పరిశీలించి సాధన చేయండి")
    visible(page, "పొడవు (m)")
    snapshot(page, "telugu")
    select(page, 0, "English")
    visible(page, "Explore and practise")
    answer(page)
    visible(page, "Check your understanding")
    answer(page)
    visible(page, "Change from before to after")
    click(page, "Progress")
    visible(page, "Your progress")
    charts(page)
    snapshot(page, "progress")
    assert "Area" in download(page, "Save results")
    assert "garden" in download(page, "Download offline lesson (.txt)").lower()
    click(page, "Educator")
    visible(page, "Does the order matter?")
    select(page, 1, re.compile("Science"))
    visible(page, "Save simulated summary")
    charts(page)
    snapshot(page, "educator")
    assert "True" in download(page, "Save simulated summary")


if __name__ == "__main__":
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        try:
            for size, mobile in [((1400,1140),False), ((390,844),True)]:
                page = browser.new_page(viewport=dict(width=size[0],height=size[1]), reduced_motion="reduce")
                page.set_default_timeout(22000)
                try:
                    page.goto((Path(__file__).parent / "docs" / "index.html").resolve().as_uri())
                    preview(page)
                    assert page.evaluate("document.documentElement.scrollWidth <= window.innerWidth + 1")
                    page.goto(ROOT)
                    check(page, mobile)
                except Exception:
                    page.screenshot(path=OUT/"diagnostic.png")
                    print(page.locator("body").inner_text()[:2500])
                    raise
                finally:
                    page.close()
        finally:
            browser.close()
