"""Optional offline UI checks. Requires Playwright and local Chrome."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
from playwright.sync_api import sync_playwright


def check(page, width, height, name):
    errors, requests = [], []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.on("request", lambda r: requests.append(r.url) if r.url.startswith("http") else None)
    page.set_viewport_size({"width":width,"height":height})
    page.goto((ROOT/"index.html").as_uri())
    assert not errors, errors
    assert page.locator(".region-card").count() == 8
    assert page.locator("#ribbonChart button").count() == 40
    assert page.evaluate("document.body.scrollWidth <= innerWidth")
    page.screenshot(path=str(ROOT/"assets"/(name+".png")), full_page=True)
    if name=="mobile":
        page.locator("#atlas").screenshot(path=str(ROOT/"assets"/"mobile-regions.png"))
    page.evaluate("window.scrollTo(0,0)")
    page.screenshot(path=str(ROOT/"assets"/(name+"-preview.png")))
    for scenario in ("M1","M2"):
        page.select_option("#scenarioSelect",scenario)
        for group in page.locator("#groupSelect option").evaluate_all("els=>els.map(e=>e.value)"):
            page.select_option("#groupSelect",group)
            for year in range(2022,2043,5):
                page.locator("#yearSlider").fill(str(year))
                assert page.evaluate("""() => {
                  const rows = currentRows().sort((a,b)=>b.pressure_index-a.pressure_index);
                  return rows.length === document.querySelectorAll('#values tbody tr').length &&
                    rows[0].region===document.querySelector('.region-card b').textContent &&
                    rows.length===document.querySelectorAll('#compassChart circle').length &&
                    rows.length===document.querySelectorAll('.bar').length &&
                    rows.length*5===document.querySelectorAll('#ribbonChart button').length &&
                    document.body.scrollWidth<=innerWidth &&
                    ![...document.querySelectorAll('svg')].some(s=>s.outerHTML.includes('NaN'));
                }"""), (scenario, group, year)
                if year==2022:
                    assert 'baseline' in page.inner_text('#gapNote')
    page.click('#reset')
    assert "Mid-West" in page.inner_text("#insightRow")
    assert "Dublin" in page.inner_text("#gapNote")
    assert "+1.47" in page.inner_text("#gapNote")
    assert page.locator("#values tbody tr").count()==8
    for metric in page.locator('#trendSelect option').evaluate_all("xs=>xs.map(e=>e.value)"):
        page.select_option('#trendSelect',metric)
        page.select_option('#metricSelect',metric)
        assert page.evaluate('trendMetric===gapMetric && trendMetric===document.querySelector("#trendSelect").value')
    for region in page.locator('#focusSelect option').evaluate_all("xs=>xs.map(e=>e.value)"):
        page.select_option('#focusSelect',region)
        assert page.locator('.region-card[aria-pressed=true] b').first.inner_text()==region
    page.select_option('#focusSelect','Midland')
    page.select_option('#compareSelect','NONE')
    assert page.locator('#trendChart circle').count()==5
    page.select_option('#compareSelect','Border')
    assert page.locator('#trendChart circle').count()==10
    for target in ['.region-card','.bar','#compassChart circle','#ribbonChart button','#trendChart circle']:
        node=page.locator(target).first
        node.focus()
        page.keyboard.press('Enter')
        assert page.evaluate('document.activeElement.hasAttribute("data-item")'),target
    page.click('#reset')
    page.locator('.region-card').last.click()
    assert page.input_value('#focusSelect')=='Dublin'
    page.locator('#ribbonChart button').first.click()
    assert page.input_value('#yearSlider')=='2022'
    page.click('a[href="#records"]')
    assert page.locator('#values').is_visible()
    page.click('a[href="#methods"]')
    assert page.locator('.explanation').is_visible()
    assert not errors and not requests,(errors, requests)
    print(name, 'passed, 40 filter combinations, 5 metrics, no network requests')


if __name__=="__main__":
    with sync_playwright() as pw:
        browser=pw.chromium.launch(channel="chrome",headless=True)
        for width,height,name in [(1440,1000,"desktop"),(390,844,"mobile")]:
            context=browser.new_context(offline=True)
            check(context.new_page(),width,height,name)
            context.close()
        browser.close()
