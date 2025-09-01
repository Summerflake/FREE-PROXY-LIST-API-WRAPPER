import requests
from bs4 import BeautifulSoup
import json

def test_proxy(proxy_string, test_url="http://httpbin.org/ip", timeout=5):

    proxies = {
        "http": f"http://{proxy_string}",
        "https": f"http://{proxy_string}"
    }

    try:
        response = requests.get(test_url, proxies=proxies, timeout=timeout)
        response.raise_for_status()
        return {"status": "✅ Working", "response": response.json()}
    except Exception as e:
        return {"status": "❌ Failed", "error": str(e)}

def fetch_table_as_json(url, head=False, proxystring=False, checkproxy=True):

    response = requests.get(url, headers={"User-Agent": "Mozilla/5.0"})
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")
    table = soup.find("table", class_="table table-striped table-bordered")

    if not table:
        print("❌ Table not found.")
        return []

    # Extract headers
    headers = [th.get_text(strip=True).lower().replace(" ", "_") for th in table.thead.find_all("th")]

    results = []
    for row in table.tbody.find_all("tr"):
        cols = [td.get_text(strip=True) for td in row.find_all("td")]
        if len(cols) != len(headers):
            continue
        entry = dict(zip(headers, cols))
        results.append(entry)

    if not results:
        return []

    if checkproxy:
        print(test_proxy(f"{results[0]['ip_address']}:{results[0]['port']}"))

    if head:
        return results[0]
    elif proxystring:
        return f"{results[0]['ip_address']}:{results[0]['port']}"
    else:
        return results


# Dictionary of proxy sources
proxy_sources = {
    "socks": "https://free-proxy-list.net/en/socks-proxy.html",
    "us": "https://free-proxy-list.net/en/us-proxy.html",
    "uk": "https://free-proxy-list.net/en/uk-proxy.html",
    "ssl": "https://free-proxy-list.net/en/ssl-proxy.html",
    "anonymous": "https://free-proxy-list.net/en/anonymous-proxy.html",
    "google": "https://free-proxy-list.net/en/google-proxy.html",
}

# Usage
instantProxy = fetch_table_as_json(proxy_sources["ssl"], proxystring=True, checkproxy=False)
print(instantProxy)

#print(json.dumps(data, indent=2))