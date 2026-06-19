import urllib.request
import os

url = "https://s3.amazonaws.com/eselectweb3/2324/106844/DENIS==DENIS/high_mobile/LEO_0064.JPG"
out_dir = r"C:\Users\Podcast Edição\Desktop\capturadefotos\fotos_com_marca_dagua"
os.makedirs(out_dir, exist_ok=True)
out_path = os.path.join(out_dir, "LEO_0064.JPG")

try:
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    with urllib.request.urlopen(req) as response, open(out_path, 'wb') as out_file:
        data = response.read()
        out_file.write(data)
    print("SUCCESS: Downloaded to", out_path)
except Exception as e:
    print("FAILED:", e)
