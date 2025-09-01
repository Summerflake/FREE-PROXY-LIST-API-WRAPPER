# FREE-PROXY-LIST-API-WRAPPER

## Overview 
A lightweight Python API wrapper for `https://free-proxy-list.net/`. This wrapper allows instant access to categorized proxy lists from public sources and provides built-in functionality to test their connectivity. It also simplifies using proxies for automation, testing, or backend requests without manual configuration. 

## Features 
- Access free proxy lists by category (SSL, SOCKS, US, UK, Anonymous, Google) 
- Convert proxy tables into structured JSON format - Retrieve the first proxy or the full list of available proxies 
- Format proxies as `IP:Port` strings for easy integration 
- Built-in proxy connectivity testing 
- Minimal dependencies for fast integration 

## Dependencies 
- [requests](https://pypi.org/project/requests/) (for HTTP requests) 
- [beautifulsoup4](https://pypi.org/project/beautifulsoup4/) (for HTML parsing) 
- [json](https://docs.python.org/3/library/json.html) (for structured output formatting) 

## Installation 
```bash 
pip install requests 
pip install beautifulsoup4 
``` 

## Usage 
> ### Test a Proxy 

```python 
test_proxy(proxy_string, test_url="http://httpbin.org/ip", timeout=5)
``` 

Test whether a proxy is functional. 
- `proxy_string (str)`: Proxy in `IP:Port` format 
- `test_url (str, optional)`: URL to test against (default:`http://httpbin.org/ip`) 
- `timeout (int, optional)`: Request timeout in seconds (default: 5) 

Returns a dictionary indicating success or failure: 
```python {"status": "✅ Working", "response": {"origin": "proxy_ip"}} ``` or ```python {"status": "❌ Failed", "error": "error message"} ``` 

> ### Fetch Proxies as JSON 

```python 
fetch_table_as_json(url, head=False, proxystring=False, checkproxy=True) 
``` 

Retrieve proxies from a category page and return them in various formats. 
- `url (str)`: URL of the proxy listing page 
- `head (bool, optional)`: If `True`, returns only the first proxy entry as a dictionary 
- `proxystring (bool, optional)`: If `True`, returns only the first proxy as `IP:Port` string 
- `checkproxy (bool, optional)`: If `True`, tests the first proxy using `test_proxy` 
Returns: 
- List of dictionaries (default) 
- First entry dictionary if `head=True` 
- `"IP:Port"` string if `proxystring=True` 

> ### Proxy Sources 
```python 
proxy_sources = { 
    "socks": "https://free-proxy-list.net/en/socks-proxy.html", 
    "us": "https://free-proxy-list.net/en/us-proxy.html", 
    "uk": "https://free-proxy-list.net/en/uk-proxy.html", 
    "ssl": "https://free-proxy-list.net/en/ssl-proxy.html", 
    "anonymous": "https://free-proxy-list.net/en/anonymous-proxy.html", 
    "google": "https://free-proxy-list.net/en/google-proxy.html"
} 
``` 

Access predefined categories of free proxies. 

Example Usage:
> #### Get first SSL proxy as string 
```python 
instantProxy = fetch_table_as_json(proxy_sources["ssl"], proxystring=True, checkproxy=False) print(instantProxy) 
# Output: "192.168.0.1:8080" 
``` 

> #### Get first proxy as dictionary 
```python 
proxy_data = fetch_table_as_json(proxy_sources["us"], head=True) print(proxy_data) 
# Output: {"ip_address": "192.168.0.1", "port": "8080", ...} 
``` 

> #### Get full list of proxies 
```python 
proxy_list = fetch_table_as_json(proxy_sources["anonymous"], checkproxy=False) print(json.dumps(proxy_list, indent=2)) 
``` 

> #### Test a proxy directly 
```python 
print(test_proxy("192.168.0.1:8080")) 
# Output: {"status": "✅ Working", "response": {"origin": "192.168.0.1"}} 
``` 

## ⚠️ Disclaimer 

This project is an **unofficial** Python wrapper for the `https://free-proxy-list.net/` API and is intended **solely for educational and non-commercial use**.

The author does **not** own or operate the `https://free-proxy-list.net/` service, nor is affiliated with it in any way.

Use of this code to access any API endpoints is done at your own risk. The author **will not be held liable** for any direct, indirect, incidental, or consequential damages arising from the use, misuse, or inability to use this code or the services it interacts with.

This project does **not** advocate or endorse any form of abuse, misuse, or violation of the terms of service of the `https://free-proxy-list.net/ API` or any related service.