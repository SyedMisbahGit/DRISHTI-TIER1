#!/usr/bin/env python3
import requests
from darsh import run_darsh
from drishti import observe

PROXY_HOST = "disp.oxylabs.io:8000"
PROXY_USER = "user-curator_1507_BLNQL"
PROXY_PASS = "nWF7Vv56R_Eg"
PROXY_URL = f"http://{PROXY_USER}:{PROXY_PASS}@{PROXY_HOST}"

def get_ip(proxies=None):
    try:
        r = requests.get(
            "https://api.ipify.org",
            timeout=10,
            proxies=proxies
        )
        return r.text.strip()
    except:
        return "Unavailable"

def main():
    print("\n🧤 TIER-1 AUTOMATED FLOW\n")
    target = input("Enter target domain / URL > ").strip()
    if not target:
        return

    darsh = run_darsh(target)

    print("\n🔍 DARSH SUMMARY")
    print(f"Target        : {darsh['target']}")
    print(f"Local status  : {darsh['local_status']}")
    print(f"Proxy status  : {darsh['proxy_status']}")
    print(f"Verdict       : {darsh['verdict']}")
    print(f"Assessment    : {darsh['note']}")

    print("\nWorking Access Path:")

    if darsh["verdict"] == "LOCAL_OK":
        local_ip = get_ip()
        proxy_ip = get_ip({"http": PROXY_URL, "https": PROXY_URL})
        print("• Investigator IP : ACCEPTED")
        print(f"• Investigator Egress IP : {local_ip}")
        print("• Victim-like IP  : ACCEPTED")
        print(f"• Victim-like Egress IP : {proxy_ip}")

    elif darsh["verdict"] == "PROXY_REQUIRED":
        proxy_ip = get_ip({"http": PROXY_URL, "https": PROXY_URL})
        print("• Investigator IP : NOT accepted")
        print("• Victim-like IP  : ACCEPTED (proxy)")
        print(f"• Victim-like Egress IP : {proxy_ip}")

    else:
        print("• Investigator IP : NOT accepted")
        print("• Victim-like IP  : NOT accepted")
        print("\nTier-1 Result: No viable access path identified")
        return

    print("\n👁️ DRISHTI – Tier-1 Victim-Path Observation")

    local = observe(darsh["target"], False)
    proxy = observe(darsh["target"], True)

    print("\n🧠 TIER-1 ANALYSIS SUMMARY")

    print("\nLOCAL PATH")
    print(f"  Reached     : {local['final_url']}" if local["final_url"]
          else f"  Access Note: {local['access_note']}")

    print("\nPROXY PATH")
    print(f"  Reached     : {proxy['final_url']}" if proxy["final_url"]
          else f"  Access Note: {proxy['access_note']}")

    diff = proxy["posts"] - local["posts"]
    if diff:
        print("\nVictim-only runtime activity observed:")
        for p in diff:
            print(f"  - {p}")

    print("\nConclusion:")
    if darsh["verdict"] == "PROXY_REQUIRED":
        print("• Access-path divergence confirmed")
        print("• Victim-visible behavior present")
        print("• Victim-like IP is the functional access path")
    else:
        print("• No access-path divergence detected")

    print("\n[+] Tier-1 session completed.")

if __name__ == "__main__":
    main()