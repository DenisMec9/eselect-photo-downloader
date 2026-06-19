import urllib.request
import json
import os
import ssl

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

folders = [
    "XX_GRUPO_02_XX==XX_GRUPO_02_XX",
    "XX_OFICIAL_XX==XX_OFICIAL_XX"
]

base_dir = r"C:\Users\Podcast Edição\Desktop\capturadefotos"
base_s3 = "https://s3.amazonaws.com/eselectweb3/"

for folder in folders:
    # We clean the folder name for local saving
    folder_name = folder.split('==')[0]
    out_dir = os.path.join(base_dir, folder_name)
    os.makedirs(out_dir, exist_ok=True)
    
    print(f"\nColetando imagens da pasta: {folder_name}")
    
    all_images = []
    page = 1
    total_pages = 1
    
    while page <= total_pages:
        url = f"https://admin.eselectweb.com/eventos/2324/106844/{folder}/pagina{page}.json"
        try:
            req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
            data = json.loads(urllib.request.urlopen(req, context=ctx).read().decode('utf-8'))
            
            # The last two elements are [total_pages, total_images]
            if len(data) >= 2 and isinstance(data[-1], int) and isinstance(data[-2], int):
                total_pages = data[-2]
                page_images = data[:-2]
            else:
                # If there is no pagination or different format
                page_images = data
                total_pages = 1
                
            all_images.extend(page_images)
            print(f"Lida página {page}/{total_pages} - {len(page_images)} fotos encontradas.")
            page += 1
        except Exception as e:
            print(f"Erro lendo página {page} da pasta {folder}: {e}")
            break
            
    print(f"Total de imagens encontradas em {folder_name}: {len(all_images)}")
    
    for idx, img_path in enumerate(all_images):
        parts = img_path.split("/")
        filename = parts[-1]
        
        # Path logic: eventos/2324/106844/FOLDER/FILENAME -> 2324/106844/FOLDER/high_mobile/FILENAME
        img_url = f"{base_s3}{parts[1]}/{parts[2]}/{parts[3]}/high_mobile/{filename}"
        out_path = os.path.join(out_dir, filename)
        
        if os.path.exists(out_path):
            continue
            
        # print(f"[{folder_name}] Baixando {idx+1}/{len(all_images)}: {filename}")
        try:
            req = urllib.request.Request(img_url, headers={'User-Agent': 'Mozilla/5.0'})
            with urllib.request.urlopen(req, context=ctx) as response, open(out_path, 'wb') as out_file:
                out_file.write(response.read())
        except Exception as e:
            print(f"Erro ao baixar {filename}: {e}")

print("\nTodos os downloads dos grupos selecionados foram concluídos com sucesso!")
