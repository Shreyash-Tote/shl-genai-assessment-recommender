import requests

URL = "https://www.shl.com/solutions/products/product-catalog/"

headers = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0.0.0 Safari/537.36"
    )
}

print("Opening SHL catalog page...")

response = requests.get(URL, headers=headers)

print("Status code:", response.status_code)

if response.status_code == 200:
    with open("data/catalog_page.html", "w", encoding="utf-8") as f:
        f.write(response.text)
    print("HTML saved as data/catalog_page.html")
else:
    print("Failed to load page")
