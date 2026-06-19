import urllib.request

test_urls = [
    "https://eselectweb3.s3.amazonaws.com/2324/106844/DENIS==DENIS/LEO_0064.JPG",
    "https://eselectweb3.s3.sa-east-1.amazonaws.com/2324/106844/DENIS==DENIS/LEO_0064.JPG",
    "https://eselectweb3.s3.amazonaws.com/eventos/2324/106844/DENIS==DENIS/LEO_0064.JPG",
    "https://eselectweb3.s3.amazonaws.com/2324/106844/DENIS==DENIS/mobile/LEO_0064.JPG",
    "https://eselectweb3.s3.amazonaws.com/2324/106844/DENIS==DENIS/thumb/LEO_0064.JPG"
]

for u in test_urls:
    try:
        req = urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'})
        resp = urllib.request.urlopen(req)
        if resp.status == 200:
            print(f"FOUND! {u}")
    except Exception as e:
        print(f"FAILED {u}: {e}")
