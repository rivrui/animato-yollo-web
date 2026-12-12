"""Run with Python Playwright, system Chromium and a path to axe.min.js."""
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright

out = Path(sys.argv[1])
out.mkdir(exist_ok=True, parents=True)
url = sys.argv[3] if len(sys.argv)>3 else "http://127.0.0.1:3031/"
with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path="/usr/bin/chromium")
    for width in (320,390,768,1440,1920):
        page = browser.new_page(viewport=dict(width=width,height=900),reduced_motion="reduce")
        page.set_default_timeout(5000)
        errors = []
        page.on("pageerror",lambda e: errors.append(str(e)))
        page.on("console",lambda m: errors.append(m.text) if m.type=="error" else None)
        page.on("response",lambda r: errors.append(r.url) if r.status>=400 else None)
        page.goto(url)
        names = page.locator("#servicios h3, #paquetes h3").all_inner_texts()
        assert page.locator("#servicios h3").count()==9
        assert page.locator("#paquetes h3").count()==3
        assert len(set(names))==12
        assert page.locator("#servicios .number").all_text_contents()==[f"{n:02d}" for n in range(1,10)]
        assert page.locator("#interest option").evaluate_all("(opts)=>opts.map(o=>o.value)")==["Diagnóstico general",*names]
        assert page.locator("[data-interest]").evaluate_all("(links)=>links.map(a=>a.dataset.interest)")==names
        page.evaluate("Promise.all([...document.images].map(i=>{i.loading='eager';return i.decode()}))")
        def fits():
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), width
        fits()
        page.screenshot(path=out/f"{width}.png",full_page=True)
        page.evaluate(Path(sys.argv[2]).read_text()+"\n;void 0")
        issues = page.evaluate("""async()=> (await axe.run()).violations.map(v=>[v.id,v.nodes.map(n=>n.target)])""")
        print(width,issues,flush=True)
        menu = page.locator("#menu")
        if menu.is_visible():
            menu.click()
            page.keyboard.press("Escape")
            assert menu.get_attribute("aria-expanded")=="false"
        for link in page.locator("nav a").all():
            if menu.is_visible():
                menu.click()
            link.click()
            target=link.get_attribute("href")
            assert page.url.endswith(target)
            assert page.locator(target).bounding_box()["y"]>=page.locator("header").bounding_box()["height"]-1
        for summary in page.locator("summary").all():
            summary.click()
            fits()
        assert page.locator("form").get_attribute("method")=="POST"
        assert page.locator("form").get_attribute("data-netlify")=="true"
        assert page.locator("form button[type=submit]").is_enabled()
        assert page.locator("form input[name=consentimiento]").count()==1
        for link in page.locator("[data-interest]").all():
            link.click()
            assert page.url.endswith("#contacto")
            assert page.locator("#selection").inner_text()=="Te interesa: "+link.get_attribute("data-interest")
            assert page.locator("#interest").input_value()==link.get_attribute("data-interest")
            assert page.locator("#email").evaluate("a=>decodeURIComponent(a.href).endsWith(document.querySelector('#interest').value)")
            fits()
        page.locator(".brand").click()
        page.locator(".hero .cta").click()
        assert "?" not in page.locator("#email").get_attribute("href")
        assert not errors, errors
        assert not issues, issues
        page.close()
    browser.close()
