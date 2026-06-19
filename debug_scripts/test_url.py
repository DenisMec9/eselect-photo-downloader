import urllib.request

urls = [
    "https://s3.amazonaws.com/eselectweb3/2324/106844/DENIS==DENIS/LEO_0064.JPG",
    "https://s3.amazonaws.com/eselectweb3/eventos/2324/106844/DENIS==DENIS/LEO_0064.JPG",
    "https://s3.amazonaws.com/eselectweb3/2324/106844/DENIS==DENIS/mobile/LEO_0064.JPG",
    "https://s3.amazonaws.com/eselectweb3/eventos/2324/106844/DENIS==DENIS/mobile/LEO_0064.JPG",
    "https://s3.amazonaws.com/eselectweb3/2324/106844/DENIS==DENIS/thumb/LEO_0064.JPG",
    "https://s3.amazonaws.com/eselectweb3/2324/106844/DENIS==DENIS/baixa/LEO_0064.JPG",
    "https://admin.eselectweb.com/eventos/2324/106844/DENIS==DENIS/LEO_0064.JPG"
]

for u in urls:
    try:
        req = urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0', 'Referer': 'https://eselectweb.com/'})
        resp = urllib.request.urlopen(req)
        print(f"SUCCESS: {u}")
    except Exception as e:
        print(f"FAILED: {u} - {e}")
