import urllib.request
import json
import os
import ssl

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

url1 = "https://admin.eselectweb.com/eventos/2324/106844/DENIS==DENIS/pagina1.json"
url2 = "https://admin.eselectweb.com/eventos/2324/106844/DENIS==DENIS/pagina2.json"

req1 = urllib.request.Request(url1, headers={'User-Agent': 'Mozilla/5.0'})
req2 = urllib.request.Request(url2, headers={'User-Agent': 'Mozilla/5.0'})

data1 = json.loads(urllib.request.urlopen(req1, context=ctx).read().decode('utf-8'))
data2 = json.loads(urllib.request.urlopen(req2, context=ctx).read().decode('utf-8'))

images = [img for img in data1[:-2] + data2[:-2]]

out_dir = r"C:\Users\Podcast Edição\Desktop\capturadefotos\fotos_com_marca_dagua"
os.makedirs(out_dir, exist_ok=True)

base_url = "https://s3.amazonaws.com/eselectweb3/"

total = len(images)
print(f"Iniciando download de {total} imagens...")

for idx, img_path in enumerate(images):
    # img_path = eventos/2324/106844/DENIS==DENIS/LEO_0064.JPG
    parts = img_path.split("/")
    filename = parts[-1]
    
    # Correct path is high_mobile
    url = f"{base_url}{parts[1]}/{parts[2]}/{parts[3]}/high_mobile/{filename}"
    
    out_path = os.path.join(out_dir, filename)
    
    # print(f"Downloading {idx+1}/{total}: {filename}")
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, context=ctx) as response, open(out_path, 'wb') as out_file:
            data = response.read()
            out_file.write(data)
    except Exception as e:
        print(f"Failed to download {filename}: {e}")

print("Todos os downloads foram concluídos com sucesso!")
