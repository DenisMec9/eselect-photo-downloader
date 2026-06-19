import os
import time
from playwright.sync_api import sync_playwright

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        )
        page = context.new_page()
        
        print("Acessando a galeria principal...")
        page.goto("https://eselectweb.com/index.html?chave_acesso_web=106844-261552", timeout=60000)
        
        time.sleep(5)
        
        # In eselectweb, the folders might have the class .folder or .pasta
        # Let's extract all elements text to see what we have
        html = page.content()
        with open("C:/Users/Podcast Edição/Desktop/capturadefotos/page_source.html", "w", encoding="utf-8") as f:
            f.write(html)
            
        print("Obtendo elementos clicáveis (pastas)...")
        # Try to find elements that could be folders
        items = page.locator("div, a, li, span").all()
        for item in items:
            try:
                text = item.inner_text().strip()
                if "DENIS" in text or "grupo" in text.lower() or "oficial" in text.lower():
                    # We might find the folders
                    print(f"Possível pasta: '{text}' com classes: {item.get_attribute('class')} id: {item.get_attribute('id')}")
            except:
                pass
                
        # Also print any JS variables that might hold the event info
        js_data = page.evaluate("""() => {
            return {
                listaEventos: typeof listaEventos !== 'undefined' ? listaEventos : null,
                array_bd: typeof array_bd !== 'undefined' ? array_bd : null,
                pastas: Array.from(document.querySelectorAll('.folder')).map(el => el.innerText)
            }
        }""")
        print("JS Data:", js_data)

        browser.close()

if __name__ == "__main__":
    run()
