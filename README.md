# DRISHTI-TIER1

**DRISHTI-TIER1** is a defensive threat-hunting framework designed to identify  
**network-based access discrimination** and **victim-visible runtime behavior**  
commonly used by phishing, impersonation, and fraud infrastructure.

This project focuses on **observation, not exploitation**.

---

## Why This Exists

During phishing and impersonation investigations, defenders frequently face:

- Targets blocking investigator IPs
- Targets allowing access only from “victim-like” networks
- Different runtime behavior depending on access path
- TLS / access-layer manipulation invisible to defenders

**DRISHTI-TIER1** addresses this by:

- Explicitly identifying *which network path works*
- Observing *what a real victim would see*
- Doing so **without modifying system networking**

---

## Core Components

### 🔍 DARSH (Access Path Determination)

Determines which network identity is accepted by a target:

- Investigator (local)
- Victim-like (proxy)

Produces a clear verdict:

- `LOCAL_OK`
- `PROXY_REQUIRED`
- `BLOCKED`

---

### 👁️ DRISHTI (Victim-Path Observation)

Observes **runtime behavior** from each access path, including:

- Final navigation
- Victim-only POST activity
- TLS / access-layer failures
- Network-dependent behavioral differences

---

### 🧤 Tier-1 (Orchestration Layer)

Tier-1 automates the full investigation flow:

1. Run **DARSH**
2. Explicitly state which access path works
3. Identify the **working egress IP**
4. Run **DRISHTI** under both network contexts
5. Compare behaviors
6. Produce a defensible conclusion

---

## Repository Structure

```text
DRISHTI-TIER1/
├── tier1.py              # Tier-1 entrypoint
│
├── core/
│   ├── darsh.py          # Access-path determination
│   └── drishti.py        # Victim-path observer
│
├── docs/
│   └── architecture.md  # Design rationale
│
├── examples/
│   └── example-run.md   # Sample Tier-1 output
│
└── README.md

How to Run
Requirements

    Python 3.10+

    Playwright (Chromium)

    Internet access

    Proxy credentials (victim-like network)

Install Dependencies

pip install playwright requests
playwright install chromium

Run Tier-1

python3 tier1.py

Enter a domain or URL when prompted.
Example Outcomes
Case 1: Proxy Required

Working Access Path:
• Investigator IP : NOT accepted
• Victim-like IP  : ACCEPTED (proxy)
• Victim-like Egress IP : x.x.x.x

➡ Victim-visible behavior observed
➡ Further investigation justified
Case 2: Local Access OK

Working Access Path:
• Investigator IP : ACCEPTED
• Investigator Egress IP : x.x.x.x
• Victim-like IP  : ACCEPTED

➡ No access discrimination detected
Case 3: Fully Blocked

Working Access Path:
• Investigator IP : NOT accepted
• Victim-like IP  : NOT accepted

➡ Tier-1 ends safely with no viable access path
What Tier-1 Does NOT Do

    ❌ No exploitation

    ❌ No forced interaction

    ❌ No data extraction

    ❌ No persistence

    ❌ No traffic replay

Tier-1 is read-only and defensive by design.
Intended Use

    Threat hunting

    Phishing / impersonation investigations

    Fraud infrastructure analysis

    SOC / Blue Team operations

Disclaimer

This project is intended for authorized defensive research only.
The author assumes no responsibility for misuse.
