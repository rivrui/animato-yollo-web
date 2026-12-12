"""Prueba la exportación con Chromium. Ejecutar desde la raíz del proyecto."""
import sys
from pathlib import Path
from zipfile import ZipFile
from playwright.sync_api import sync_playwright

out=Path(sys.argv[2])
out.mkdir(parents=True,exist_ok=True)
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=("/usr/bin/chromium" if Path("/usr/bin/chromium").exists() else pw.chromium.executable_path))
    page=browser.new_page(viewport={"width":1440,"height":900})
    page.set_default_timeout(5000)
    errors=[]
    page.on("pageerror",lambda e:errors.append(str(e)))
    page.on("console",lambda m:errors.append(m.text) if m.type=="error" else None)
    page.goto(sys.argv[1]+"editor.html")
    page.wait_for_selector("#save:enabled")
    page.evaluate("preview.querySelector('.hero-logo').decode()")
    page.screenshot(path=out/"editor.png")
    page.select_option("#sections","servicios")
    x,y=page.evaluate("""()=>{
        const r=preview.querySelector('#servicios h3').getBoundingClientRect();
        return [frame.getBoundingClientRect().left+r.left+5,r.top+10];
    }""")
    page.mouse.click(x,y)
    assert "Branding" in page.input_value("#text")
    page.fill("#text","Prueba <texto> & marca")
    assert page.evaluate("preview.querySelector('[data-interest]').dataset.interest")=="Prueba <texto> & marca"
    page.click("#reset")
    assert "Branding" in page.input_value("#text")
    service="Optimización de Call Centers e Inteligencia de Datos"
    page.select_option("#items",label=service)
    assert page.input_value("#text")==service
    page.evaluate("preview.querySelectorAll('#servicios h3')[4].scrollIntoView({block:'center',behavior:'instant'})")
    page.screenshot(path=out/"editor-servicio.png")
    page.fill("#text","Diagnóstico general")
    assert page.is_disabled("#save")
    page.fill("#text","Prueba <texto> & marca")
    assert page.evaluate("preview.querySelector('#interest').options[5].value")=="Prueba <texto> & marca"
    assert page.evaluate("preview.querySelectorAll('[data-interest]')[4].dataset.interest")=="Prueba <texto> & marca"
    page.select_option("#sections","portafolio")
    page.locator("#items").select_option(label="Imagen de Norte Café")
    page.set_input_files("#file","assets/concepto-2.webp")
    page.wait_for_selector("#file:enabled")
    page.fill("#alt","Prueba de imagen")
    page.set_viewport_size({"width":320,"height":840})
    assert page.evaluate("document.documentElement.scrollWidth<=320")
    with page.expect_download() as dl:
        page.click("#save")
    dl.value.save_as(out/"test.zip")
    with ZipFile(out/"test.zip") as z:
        assert z.testzip() is None
        html=z.read("index.html").decode()
        assert "Prueba &lt;texto&gt; &amp; marca" in html
        assert "Prueba de imagen" in html
        assert "blob:" not in html and "data-edit" not in html
        assert z.read("assets/concepto-1.webp")!=Path("assets/concepto-1.webp").read_bytes()
        for p in Path("assets/brand").glob("*"):
            assert p.read_bytes()==z.read(str(p))
        z.extractall(out/"export")
    assert not errors,errors
    browser.close()
