#!/usr/bin/env python3
import requests
import warnings

warnings.filterwarnings("ignore")

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
TIMEOUT = 10

PROXY_HOST = "disp.oxylabs.io:8000"
PROXY_USER = "user-curator_1507_BLNQL"
PROXY_PASS = "nWF7Vv56R_Eg"
PROXY_URL = f"http://{PROXY_USER}:{PROXY_PASS}@{PROXY_HOST}"

def normalize(url):
    return url if url.startswith("http") else "https://" + url

def head(url, proxies=None):
    try:
        r = requests.head(
            url,
            timeout=TIMEOUT,
            allow_redirects=True,
            verify=False,
            headers={"User-Agent": UA},
            proxies=proxies
        )
        return r.status_code
    except:
        return None

def run_darsh(target):
    url = normalize(target)

    local = head(url)
    proxy = head(url, proxies={"http": PROXY_URL, "https": PROXY_URL})

    if local and local < 400:
        verdict = "LOCAL_OK"
        note = "Direct access path functional"
    elif proxy and proxy < 400:
        verdict = "PROXY_REQUIRED"
        note = "Direct path restricted; alternate path functional"
    else:
        verdict = "BLOCKED"
        note = "No tested access path functional"

    return {
        "target": url,
        "local_status": local,
        "proxy_status": proxy,
        "verdict": verdict,
        "note": note
    }