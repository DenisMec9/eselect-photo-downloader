import urllib.request
import urllib.parse

part = urllib.parse.quote("DENIS==DENIS")
urls = [
    f"https://s3.amazonaws.com/eselectweb3/2324/106844/{part}/LEO_0064.JPG",
    f"https://s3.amazonaws.com/eselectweb3/eventos/2324/106844/{part}/LEO_0064.JPG",
    f"https://s3.amazonaws.com/eselectweb3/2324/106844/{part}/mobile/LEO_0064.JPG",
    f"https://s3.amazonaws.com/eselectweb3/eventos/2324/106844/{part}/mobile/LEO_0064.JPG"
]

for u in urls:
    try:
        req = urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'})
        resp = urllib.request.urlopen(req)
        print(f"SUCCESS: {u}")
    except Exception as e:
        print(f"FAILED: {u} - {e}")
