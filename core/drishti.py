#!/usr/bin/env python3
from playwright.sync_api import sync_playwright, TimeoutError, Error

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
TIMEOUT = 20_000

PROXY_HOST = "disp.oxylabs.io:8000"
PROXY_USER = "user-curator_1507_BLNQL"
PROXY_PASS = "nWF7Vv56R_Eg"

def observe(url, use_proxy):
    label = "PROXY (Victim-like)" if use_proxy else "LOCAL (Investigator)"
    print(f"\n🧪 {label} SESSION")

    activity = {
        "posts": set(),
        "final_url": None,
        "access_note": None
    }

    with sync_playwright() as p:
        launch = {"headless": True, "args": ["--no-sandbox"]}

        if use_proxy:
            launch["proxy"] = {
                "server": f"http://{PROXY_HOST}",
                "username": PROXY_USER,
                "password": PROXY_PASS
            }

        browser = p.chromium.launch(**launch)
        context = browser.new_context(user_agent=UA)
        page = context.new_page()

        page.on(
            "request",
            lambda r: (
                activity["posts"].add(r.url),
                print(f"[POST] {r.url}")
            ) if r.method == "POST" else None
        )

        try:
            page.goto(url, timeout=TIMEOUT, wait_until="domcontentloaded")
            activity["final_url"] = page.url
            print(f"[NAV ] {page.url}")

        except TimeoutError:
            activity["access_note"] = "Request did not complete"
            print("Access Layer: request stalled or filtered")

        except Error as e:
            if "ERR_CERT" in str(e):
                activity["access_note"] = "TLS trust failure"
                print("Access Layer: TLS trust failure (victim-visible)")
            else:
                activity["access_note"] = "Navigation blocked"
                print("Access Layer: navigation blocked")

        browser.close()

    return activity