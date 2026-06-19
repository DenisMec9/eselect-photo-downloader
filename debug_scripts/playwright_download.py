import os
import time
from playwright.sync_api import sync_playwright

out_dir = r"C:\Users\Podcast Edição\Desktop\capturadefotos\fotos_com_marca_dagua"
os.makedirs(out_dir, exist_ok=True)

def run():
    with sync_playwright() as p:
        # Use a real user agent
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        )
        page = context.new_page()
        
        print("Acessando a galeria...")
        page.goto("https://eselectweb.com/index.html?chave_acesso_web=106844-261552", timeout=60000)
        
        # Let JS run for a bit
        time.sleep(3)
        
        print("Tentando injetar login forçado via JS ou interagir com campos invisíveis...")
        
        # In eselectweb, sometimes the modal is just overlaid. We can force fill and force click any of the known login fields
        try:
            # First possibility
            page.fill("#chave_acesso_web", "106844-261552", force=True)
            page.click("button#acesso_web", force=True)
        except:
            pass
            
        try:
            # Second possibility if it has another ID
            page.fill("input.form-username", "106844-261552", force=True)
            page.click("button:has-text('Acessar')", force=True)
        except:
            pass
            
        try:
            # Third possibility: if there is a JS function
            page.evaluate("if(typeof acesso_web === 'function') acesso_web();")
        except:
            pass

        print("Aguardando carregamento da galeria (elementos .links a)...")
        # We poll to see if links appear
        for i in range(15):
            count = page.locator(".links a").count()
            if count > 0:
                print(f"Links apareceram! Contagem: {count}")
                break
            time.sleep(1)
            
        print("Rolando a página para carregar as fotos...")
        for _ in range(15):
            page.evaluate("window.scrollBy(0, 1500)")
            time.sleep(1)
            
        links = page.locator(".links a").all()
        print(f"Encontradas {len(links)} imagens na galeria.")
        
        if len(links) == 0:
            print("Falha: Nenhuma imagem carregada.")
            browser.close()
            return
            
        for idx, link in enumerate(links):
            try:
                href = link.get_attribute("href")
                img = link.locator("img").first
                src = img.get_attribute("src") if img else None
                
                url_to_download = src if src else href
                if not url_to_download:
                    continue
                    
                filename = url_to_download.split('/')[-1]
                if '?' in filename: filename = filename.split('?')[0]
                out_path = os.path.join(out_dir, filename)
                
                print(f"Baixando {idx+1}/{len(links)}: {filename}")
                
                script = f"""
                async () => {{
                    const response = await fetch('{url_to_download}');
                    const blob = await response.blob();
                    return new Promise(resolve => {{
                        const reader = new FileReader();
                        reader.onloadend = () => resolve(reader.result);
                        reader.readAsDataURL(blob);
                    }});
                }}
                """
                data_url = page.evaluate(script)
                import base64
                if data_url and ',' in data_url:
                    base64_data = data_url.split(',')[1]
                    with open(out_path, "wb") as f:
                        f.write(base64.b64decode(base64_data))
            except Exception as e:
                print(f"Erro ao baixar: {e}")

        browser.close()
        print("Concluído!")

if __name__ == "__main__":
    run()
