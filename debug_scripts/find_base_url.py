import os
import json
import urllib.request
import time

def run():
    print("Fetching via API to see if there's an alternative path...")
    url1 = "https://admin.eselectweb.com/eventos/2324/106844/DENIS==DENIS/pagina1.json"
    req1 = urllib.request.Request(url1, headers={'User-Agent': 'Mozilla/5.0'})
    data1 = json.loads(urllib.request.urlopen(req1).read().decode('utf-8'))
    
    # Try different bucket names or formats
    test_urls = [
        f"https://admin.eselectweb.com/{data1[0]}",
        f"https://s3.amazonaws.com/eselectweb3/eventos/2324/106844/DENIS==DENIS/mobile/{data1[0].split('/')[-1]}",
        f"https://s3.sa-east-1.amazonaws.com/eselectweb3/{data1[0]}",
        f"https://s3.sa-east-1.amazonaws.com/eselectweb3/2324/106844/DENIS==DENIS/mobile/{data1[0].split('/')[-1]}",
        f"https://s3.amazonaws.com/eselectweb/{data1[0]}",
        f"https://s3.sa-east-1.amazonaws.com/eselectweb/{data1[0]}",
        f"https://s3.sa-east-1.amazonaws.com/eselectweb3/eventos/2324/106844/DENIS==DENIS/{data1[0].split('/')[-1]}",
        f"https://admin.eselectweb.com/img/{data1[0]}",
    ]
    
    for u in test_urls:
        try:
            req = urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'})
            resp = urllib.request.urlopen(req)
            if resp.status == 200:
                print(f"FOUND! {u}")
                return u
        except Exception as e:
            pass
            
    print("Could not find the correct base URL.")

run()
