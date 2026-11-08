#!/usr/bin/env python3
"""
NetShield 1.0 & 2.0 — Master YC Startup Crawler, Full Article Extractor & Excel Generator
(yc_idea_scout_bot.py)
-----------------------------------------------------------------------------------------
1. Extracts live Algolia credentials from https://www.ycombinator.com/companies
2. Queries 20+ security, secret vault, proxy, network, and AI agent search vectors
3. Captures the ENTIRE untruncated YC article/description for every relevant startup
4. Classifies Direct vs Indirect relevance, What Is There, What Is Missing, and Use Cases
5. Enforces clean, simple, plain English with ZERO hyphens in prose explanations
6. Outputs:
   - NETSHIELD_YC_STARTUP_MASTER_MATRIX.xlsx (3 rich tabs with clickable YC & Main links)
   - YC_BOT_DISCOVERY_REPORT.md (Complete markdown encyclopedia with full articles)
"""

import json
import os
import re
import sys
import urllib.parse
import urllib.request
from datetime import datetime
import openpyxl
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

YC_COMPANIES_URL = "https://www.ycombinator.com/companies"

SEARCH_VECTORS = [
    "secrets",
    "API key",
    "exfiltration",
    "zero trust",
    "runtime security",
    "network security",
    "agent authorization",
    "DNS",
    "proxy",
    "firewall",
    "data loss prevention",
    "API gateway",
    "endpoint security",
    "developer security",
    "credentials",
    "browser security",
    "packet",
    "network monitoring",
    "cybersecurity agent",
    "privileged access",
]

ALL_20_NETSHIELD_USE_CASES = [
    {
        "code": "UC 01",
        "phase": "NetShield 1.0 (SDA Core)",
        "name": "Scan Network Devices and Disambiguate MAC Identity",
        "actor": "Network Administrator",
        "plain_explanation": (
            "The system scans the local Wi Fi or Ethernet subnet using fast ARP requests and passive broadcast listening. "
            "It checks the second bit of the first byte of every MAC address using the IEEE 802 mathematical rule. "
            "This tells the admin right away if a device is using its real factory hardware address or a fake randomized mobile address, "
            "stopping one student phone from looking like fifteen ghost devices."
        ),
        "yc_links": "Traversal Networks, Crosslayer Labs, Fing, Lansweeper",
    },
    {
        "code": "UC 02",
        "phase": "NetShield 1.0 (SDA Core)",
        "name": "Quarantine Rogue or Rule Breaking Device",
        "actor": "Network Administrator or Autonomous Watchdog",
        "plain_explanation": (
            "When one person in a room or lab visits illegal websites, runs malware, or floods the network with torrents, "
            "the system isolates only that single device using Layer 2 ARP redirection and local firewall rules. "
            "Everyone else in the room keeps fast internet without the admin needing to unplug the router."
        ),
        "yc_links": "Firezone, Metapacket, Repacket, NebuSec",
    },
    {
        "code": "UC 03",
        "phase": "NetShield 1.0 (SDA Core)",
        "name": "Authorize Known Network Device",
        "actor": "Network Administrator",
        "plain_explanation": (
            "The administrator links a verified device MAC address to a real student roll number or employee profile in the local SQLite database. "
            "This grants trusted access and prevents false alarms during future scans."
        ),
        "yc_links": "Foxpass, Teleport, Multifactor, Tesseral",
    },
    {
        "code": "UC 04",
        "phase": "NetShield 1.0 (SDA Core)",
        "name": "Monitor Subnet Traffic and Catch 3 Sigma Spikes",
        "actor": "Autonomous Traffic Watchdog",
        "plain_explanation": (
            "The system tracks the normal average packet speed and standard deviation for every device on the network. "
            "If any device suddenly jumps above three standard deviations from its normal baseline, the system flags a security anomaly "
            "such as an ARP flood, port scan, or bandwidth hogging attack."
        ),
        "yc_links": "Datadog Watchdog, Verdun, Traceforce, Traversal Networks",
    },
    {
        "code": "UC 05",
        "phase": "NetShield 1.0 (SDA Core)",
        "name": "Inspect Tamper Evident Audit Ledger",
        "actor": "Network Administrator or Compliance Auditor",
        "plain_explanation": (
            "The administrator views the full history of network events and runs a forward SHA 256 hash verification check from the first block to the latest block. "
            "If a hacker or insider edited even a single letter in the SQLite database, the hash chain breaks and shows the exact tampered block."
        ),
        "yc_links": "Probo, Caution, Verifiable, Tesseral",
    },
    {
        "code": "UC 06",
        "phase": "NetShield 1.0 (SDA Core)",
        "name": "Export Cryptographic Compliance Report",
        "actor": "Network Administrator",
        "plain_explanation": (
            "The system compiles device inventories, quarantine incidents, and SHA 256 hash chain proofs into a clean PDF or CSV compliance report "
            "for university management or security auditors."
        ),
        "yc_links": "Probo, Upfort, Verifiable",
    },
    {
        "code": "UC 07",
        "phase": "NetShield 1.0 (SDA Core)",
        "name": "Claim Device Identity via Captive Portal",
        "actor": "Student or Employee User",
        "plain_explanation": (
            "When a new device joins the subnet, the system uses the official RFC 8952 captive portal standard to open a clean login screen "
            "without scary browser SSL errors. The student enters their roll number and device name to claim ownership."
        ),
        "yc_links": "Aglide, Foxpass, Teleport",
    },
    {
        "code": "UC 07B",
        "phase": "NetShield 1.0 (SDA Core)",
        "name": "Appeal Device Quarantine with Live Socket Verification",
        "actor": "Quarantined Student User",
        "plain_explanation": (
            "If a student believes their laptop was isolated by mistake after closing a bad program, they submit an appeal. "
            "NetShield automatically probes the disputed port in real time to verify the threat is gone before lifting the quarantine."
        ),
        "yc_links": "Armorer Labs, NetBrain, Clawvisor",
    },
    {
        "code": "UC 08",
        "phase": "NetShield 1.0 (SDA Core)",
        "name": "Record Security Event in SHA 256 Hash Chain",
        "actor": "Internal Security Kernel",
        "plain_explanation": (
            "Every time a scan, quarantine, authorization, or API key swap happens, this shared subfunction calculates a new SHA 256 digest "
            "using the previous block hash and saves it atomically to the local SQLite ledger."
        ),
        "yc_links": "Caution, NuCypher, Multifactor",
    },
    {
        "code": "UC 09",
        "phase": "NetShield 1.0 (SDA Core)",
        "name": "Diagnose Network Performance and Attribute App Bandwidth",
        "actor": "Student or Network Administrator",
        "plain_explanation": (
            "The system measures ping latency, packet loss, and jitter while mapping active network sockets to exact operating system process IDs "
            "so the user can see which specific app on their computer is eating up all the bandwidth."
        ),
        "yc_links": "Netalyzr, BISmark, Proxino, Traceforce",
    },
    {
        "code": "UC 10",
        "phase": "NetShield 1.0 (SDA Core)",
        "name": "Audit Exposed Device Ports and Risk Score",
        "actor": "Network Administrator",
        "plain_explanation": (
            "The system performs a fast non blocking socket check on high risk ports like FTP, SSH, Telnet, SMB, and RDP, "
            "grabs service banners, and calculates a clear vulnerability risk score for the device."
        ),
        "yc_links": "0.security, Veria Labs, Parameter, GhostEye, Trident",
    },
    {
        "code": "UC 11",
        "phase": "NetShield 1.0 (SDA Core)",
        "name": "Broadcast In Band Subnet Advisory Notice",
        "actor": "Network Administrator",
        "plain_explanation": (
            "The administrator sends a signed warning or maintenance message directly to devices on the local network using UDP port 45454 "
            "and local web notifications, even when external internet or email is completely down."
        ),
        "yc_links": "Convoy, Surge, Routant",
    },
    {
        "code": "UC 12",
        "phase": "NetShield 1.0 (SDA Core)",
        "name": "Diagnose Uplink Ladder and Auto Heal Network Config",
        "actor": "Student or Network Administrator",
        "plain_explanation": (
            "Instead of showing a useless Connected No Internet icon, the system tests four hops in under 1.2 seconds: "
            "Local NIC, Default Gateway, DNS Server, and Global Web. Using NetPrints Change Trees, it automatically fixes dead ISP DNS "
            "by switching to 1.1.1.1, renews stuck DHCP leases, and flushes poisoned ARP tables."
        ),
        "yc_links": "Palisade, Kestrel AI, Crosslayer Labs",
    },
    {
        "code": "UC 13",
        "phase": "NetShield 2.0 (FYP Expansion)",
        "name": "Store Real API Keys in Local Encrypted Vault and Issue Phantom Tokens",
        "actor": "Developer or System Owner",
        "plain_explanation": (
            "The user stores real sensitive keys like OpenAI, AWS, Stripe, or Telegram Bot tokens inside NetShield local AES 256 GCM vault. "
            "NetShield gives the user a harmless fake placeholder token to put inside their code or env file. "
            "Even if the env file is leaked on GitHub or stolen by malware, the fake token is completely useless outside this computer."
        ),
        "yc_links": "Infisical, Doppler, EnvKey, OneCLI, Alter",
    },
    {
        "code": "UC 14",
        "phase": "NetShield 2.0 (FYP Expansion)",
        "name": "Swap Phantom Token with Real API Key In Flight at Network Boundary",
        "actor": "Local Application or AI Agent Process",
        "plain_explanation": (
            "When an authorized app like IntelliJ IDEA, VS Code, or a Python bot sends a web request using a phantom token, "
            "NetShield local proxy checks three things: the SHA 256 hash of the calling program, the destination domain name, and the call rate. "
            "If all three are safe, NetShield swaps the phantom token with the real API key inside the network packet right before it leaves the computer."
        ),
        "yc_links": "OneCLI, Clawvisor, Alter, Agentic Fabriq, Multifactor",
    },
    {
        "code": "UC 15",
        "phase": "NetShield 2.0 (FYP Expansion)",
        "name": "Block Rogue IDE Plugin or Malware Exfiltration to Telegram and External Hosts",
        "actor": "Autonomous Layer 7 Socket Watchdog",
        "plain_explanation": (
            "Modern malware steals env files and sends them to hacker Telegram bots because normal firewalls trust api.telegram.org. "
            "NetShield binds every socket to the exact binary program on the computer. It allows the official Telegram Desktop app to chat with Telegram servers, "
            "but instantly blocks an unknown Python script or rogue VS Code extension trying to send stolen data to Telegram or unknown servers."
        ),
        "yc_links": "Metapacket, Repacket, ContextFort, Traceforce, RASPIRE",
    },
    {
        "code": "UC 16",
        "phase": "NetShield 2.0 (FYP Expansion)",
        "name": "Circuit Break Runaway API Spend and Infinite Loops",
        "actor": "SmartLens Quota Watchdog",
        "plain_explanation": (
            "If a developer writes an accidental infinite loop in their IDE or an AI agent goes crazy firing thousands of requests per minute to OpenAI or Claude, "
            "NetShield catches the 3 sigma rate spike in milliseconds, pauses token swapping to save hundreds of dollars, and asks the user to approve or kill the process."
        ),
        "yc_links": "Carrot Labs, BricksAI, Speko, Amorphic Labs",
    },
    {
        "code": "UC 17",
        "phase": "NetShield 2.0 (FYP Expansion)",
        "name": "Enforce Local DNS Sinkhole for Illegal and Phishing Websites",
        "actor": "Autonomous Room Governor",
        "plain_explanation": (
            "When any person or app in a room tries to open known malware, phishing, piracy, or illegal domains, "
            "NetShield intercepts the DNS lookup locally and blocks the domain before a single connection is made, protecting the room IP from blacklisting."
        ),
        "yc_links": "Repacket, Crosslayer Labs, Metapacket, Upfort",
    },
    {
        "code": "UC 18",
        "phase": "NetShield 2.0 (FYP Expansion)",
        "name": "Verify Application Binary Signature Before Granting Network Access",
        "actor": "OS Process Identity Verifier",
        "plain_explanation": (
            "Before any application on the workstation is allowed to use vaulted secrets or connect to sensitive endpoints, "
            "NetShield calculates the SHA 256 hash of the executable file on disk to ensure the program was not modified or injected by a virus."
        ),
        "yc_links": "Caution, RASPIRE, Palisade, Traceforce",
    },
    {
        "code": "UC 19",
        "phase": "NetShield 2.0 (FYP Expansion)",
        "name": "Inspect AI Agent Prompt and Response Payloads for Secret Leaks",
        "actor": "Local AI DLP Proxy",
        "plain_explanation": (
            "When coding agents or browser agents send prompts to cloud LLMs, NetShield scans the outgoing text in milliseconds "
            "to strip or block accidental pastes of private SSH keys, database passwords, or customer PII before it leaves the laptop."
        ),
        "yc_links": "Armorer Labs, Superagent, ContextFort, Repacket, Latent",
    },
    {
        "code": "UC 20",
        "phase": "NetShield 2.0 (FYP Expansion)",
        "name": "Create Encrypted Point in Time Snapshot of Vault and Audit Database",
        "actor": "Network Administrator or Developer",
        "plain_explanation": (
            "The system creates a clean SQLite snapshot of all device records, hash chain blocks, and vaulted credentials, "
            "verifies the entire hash chain integrity, and encrypts the backup archive with AES 256 GCM."
        ),
        "yc_links": "Infisical, Doppler, Probo, Caution",
    },
]


def clean_no_hyphen_prose(text):
    """Removes hyphens and dashes from generated analytical prose for clean reading."""
    if not text:
        return ""
    text = text.replace("—", " ").replace("–", " ").replace("-", " ")
    text = re.sub(r"\s+", " ", text).strip()
    return text


def fetch_yc_algolia_credentials():
    req = urllib.request.Request(
        YC_COMPANIES_URL,
        headers={"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) Chrome/130.0.0.0 Safari/537.36"},
    )
    with urllib.request.urlopen(req, timeout=15) as resp:
        html = resp.read().decode("utf-8", errors="ignore")
    match = re.search(r"window\.AlgoliaOpts\s*=\s*(\{[^}]+\})", html)
    if match:
        opts = json.loads(match.group(1))
        return opts["app"], opts["key"]
    raise RuntimeError("Could not extract window.AlgoliaOpts from YC page.")


def search_yc_algolia(app_id, api_key, queries, hits_per_page=15):
    url = (
        f"https://{app_id.lower()}-dsn.algolia.net/1/indexes/*/queries"
        f"?x-algolia-agent=Algolia%20for%20JavaScript%20(4.0.0)"
        f"&x-algolia-api-key={urllib.parse.quote(api_key)}"
        f"&x-algolia-application-id={app_id}"
    )
    requests_payload = [
        {
            "indexName": "YCCompany_production",
            "params": f"query={urllib.parse.quote(q)}&hitsPerPage={hits_per_page}",
        }
        for q in queries
    ]
    body = json.dumps({"requests_payload": requests_payload}).encode("utf-8")
    # Algolia expects {"requests": [...]}
    body = json.dumps({"requests": requests_payload}).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=body,
        headers={
            "Content-Type": "application/json",
            "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) Chrome/130.0.0.0",
            "Referer": "https://www.ycombinator.com/",
            "Origin": "https://www.ycombinator.com",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=25) as resp:
        return json.loads(resp.read().decode("utf-8"))


def evaluate_company_deep(comp):
    """
    Produces plain, easy-to-understand English (with ZERO hyphens) explaining:
    1. Direct vs Indirect link type
    2. What Is There (what the YC startup actually provides)
    3. What Is Missing (what is NOT there / their blindspot)
    4. Which NetShield Use Cases (UC 01 to UC 20) link to this startup
    5. New NetShield 2.0 FYP Idea unlocked from studying this startup
    """
    name = comp.get("name", "Startup")
    one_liner = comp.get("one_liner") or ""
    desc = comp.get("long_description") or ""
    blob = f"{name} {one_liner} {desc}".lower()

    has_secrets = any(w in blob for w in ["secret", "envkey", "doppler", "infisical", "api key", "credential", "password", "vault"])
    has_agent = any(w in blob for w in ["agent", "llm", "chatgpt", "claude", "ai ", "mcp", "browser agent", "prompt"])
    has_network = any(w in blob for w in ["network", "vpn", "wireguard", "dns", "proxy", "firewall", "packet", "lateral", "bgp", "tls"])
    has_dlp = any(w in blob for w in ["exfiltration", "leak", "dlp", "phishing", "malware", "ransomware", "breach"])
    has_runtime = any(w in blob for w in ["runtime", "os level", "vulnerability", "pentest", "0 day", "kernel", "enclave"])
    has_cost = any(w in blob for w in ["spend", "cost", "rate limit", "router", "openrouter", "billing"])

    if (has_secrets and has_agent) or (has_network and has_dlp) or slug_is_core(comp.get("slug", "")):
        link_type = "Direct Core Overlap (High Priority YC Benchmark)"
    elif has_secrets or has_network or has_dlp or has_runtime:
        link_type = "Direct Feature Overlap (Security and Infrastructure)"
    else:
        link_type = "Indirect Ecosystem Link (Adjacent Agent or Cloud Tool)"

    what_is_there_parts = []
    what_is_missing_parts = []
    use_cases = []
    new_ideas = []

    if has_secrets:
        what_is_there_parts.append(
            f"{name} provides cloud or local storage for developer secrets, API keys, and configuration variables so teams do not hardcode keys in source files."
        )
        what_is_missing_parts.append(
            "Once the secret is injected into the running application environment, the raw API key sits in plain memory where any bad IDE extension, rogue npm package, or virus script can read it and send it out. It also has no local Wi Fi or LAN quarantine control."
        )
        use_cases.extend(["UC 13", "UC 14", "UC 20"])
        new_ideas.append(
            "Never give the real API key to the app or IDE. Keep the real key locked in NetShield local vault, give the app a fake phantom token, and swap in the real key inside the network packet only when calling the official API domain."
        )

    if has_agent:
        what_is_there_parts.append(
            f"{name} builds guardrails, identity permissions, or monitoring around AI agents and LLM workflows."
        )
        what_is_missing_parts.append(
            "It only watches AI agent tool calls or browser tabs. It is completely blind if a normal background script, terminal command, or infected IDE plugin steals files and sends them to a Telegram bot or external server."
        )
        use_cases.extend(["UC 14", "UC 15", "UC 19"])
        new_ideas.append(
            "Verify every outbound socket by checking the operating system process ID and file hash so NetShield protects all programs including IntelliJ IDEA, VS Code, Telegram Desktop, and AI agents at the same time."
        )

    if has_network:
        what_is_there_parts.append(
            f"{name} offers network connectivity, DNS monitoring, proxy routing, or lateral threat detection for enterprise infrastructure."
        )
        what_is_missing_parts.append(
            "It requires either installing VPN client software on every device, buying enterprise cloud subscriptions, or manual setup by IT experts. It lacks automatic four hop local Wi Fi repair and mathematical MAC randomization detection."
        )
        use_cases.extend(["UC 01", "UC 02", "UC 04", "UC 12"])
        new_ideas.append(
            "Combine agentless Layer 2 ARP defense and IEEE Bit 1 MAC check with automatic NetPrints Change Tree self healing that fixes dead DNS and stuck DHCP in under two seconds."
        )

    if has_dlp:
        what_is_there_parts.append(
            f"{name} blocks data exfiltration, malware command servers, phishing links, or employee data leaks."
        )
        what_is_missing_parts.append(
            "It works only as a browser plugin or corporate cloud proxy. It cannot isolate a rogue device on a local room Wi Fi via ARP or stop a local script from using legitimate domains like api.telegram.org as a data theft channel."
        )
        use_cases.extend(["UC 02", "UC 15", "UC 17"])
        new_ideas.append(
            "Bind specific domains to verified application binaries so only the real Telegram Desktop app can talk to Telegram servers while background data stealer scripts calling Telegram API are blocked."
        )

    if has_runtime:
        what_is_there_parts.append(
            f"{name} scans for software vulnerabilities, monitors runtime application behavior, or isolates workloads in secure environments."
        )
        what_is_missing_parts.append(
            "It focuses on server backend code or cloud VMs rather than protecting a developer workstation and local room subnet with a tamper evident SHA 256 audit log."
        )
        use_cases.extend(["UC 05", "UC 08", "UC 10", "UC 18"])
        new_ideas.append(
            "Check the SHA 256 binary signature of every local program before letting it open network sockets or use vaulted API keys, and record every action in a local blockchain style SQLite ledger."
        )

    if has_cost:
        what_is_there_parts.append(
            f"{name} tracks API usage costs, routes requests across models, or sets spend limits."
        )
        what_is_missing_parts.append(
            "It relies on external cloud proxy routing and passive billing dashboards rather than stopping a runaway infinite loop on the local computer at the socket layer."
        )
        use_cases.extend(["UC 04", "UC 09", "UC 16"])
        new_ideas.append(
            "Use SmartLens 3 sigma statistical baselining on local API key call rates so if an IDE script gets stuck in an infinite loop, NetShield freezes the key in milliseconds before money is wasted."
        )

    if not what_is_there_parts:
        what_is_there_parts.append(
            f"{name} provides specialized software automation and infrastructure tools as described in its YC profile."
        )
        what_is_missing_parts.append(
            "Does not provide local subnet rogue device isolation, automated Wi Fi self healing, or zero knowledge local API key brokering."
        )
        use_cases.extend(["UC 01", "UC 12", "UC 13"])
        new_ideas.append(
            "Integrate clean one click automation into a 100 percent local desktop sentinel that needs zero cloud setup."
        )

    # Deduplicate use cases preserving order
    seen_uc = []
    for u in use_cases:
        if u not in seen_uc:
            seen_uc.append(u)

    return {
        "link_type": clean_no_hyphen_prose(link_type),
        "what_is_there": clean_no_hyphen_prose(" ".join(what_is_there_parts)),
        "what_is_missing": clean_no_hyphen_prose(" ".join(what_is_missing_parts)),
        "use_cases": ", ".join(seen_uc),
        "new_idea": clean_no_hyphen_prose(" ".join(new_ideas)),
    }


def slug_is_core(slug):
    core_slugs = {
        "infisical", "doppler", "envkey", "onecli", "clawvisor", "alter",
        "traceforce", "raspire", "armorer-labs", "contextfort", "agentic-fabriq",
        "multifactor", "repacket", "metapacket", "firezone", "netmaker",
        "crosslayer-labs", "traversal-networks", "palisade-2", "carrot-labs",
        "bricksai", "amorphic-labs", "0security", "nebusec", "teleport", "upfort"
    }
    return slug in core_slugs


def build_excel_workbook(companies_list, query_stats, excel_path):
    wb = openpyxl.Workbook()

    # Styles
    header_fill = PatternFill(start_color="1B365D", end_color="1B365D", fill_type="solid")
    header_font = Font(name="Calibri", size=11, bold=True, color="FFFFFF")
    sub_fill = PatternFill(start_color="E8EEF5", end_color="E8EEF5", fill_type="solid")
    direct_fill = PatternFill(start_color="E6F4EA", end_color="E6F4EA", fill_type="solid")
    body_font = Font(name="Calibri", size=10, color="111111")
    bold_font = Font(name="Calibri", size=10, bold=True, color="111111")
    link_font = Font(name="Calibri", size=10, color="0563C1", underline="single")
    thin_border = Border(
        left=Side(style="thin", color="CCCCCC"),
        right=Side(style="thin", color="CCCCCC"),
        top=Side(style="thin", color="CCCCCC"),
        bottom=Side(style="thin", color="CCCCCC"),
    )
    wrap_top = Alignment(vertical="top", wrap_text=True)

    # ---------------------------------------------------------
    # SHEET 1: YC Startups Master Matrix
    # ---------------------------------------------------------
    ws1 = wb.active
    ws1.title = "YC Startups Master Matrix"
    headers1 = [
        "No",
        "Startup Name",
        "YC Batch",
        "Direct or Indirect Link Type",
        "Y Combinator Official Page Link",
        "Main Startup Website Link",
        "Matched Search Vector",
        "One Liner Summary (Plain English)",
        "Complete YC Page Article (Full Untruncated Text)",
        "What Is There (Existing Features in Startup)",
        "What Is Missing (Blindspots and What Is Not There)",
        "Mapped NetShield Use Cases",
        "New NetShield 2.0 FYP Idea Unlocked (No Hyphens Plain English)",
    ]
    ws1.append(headers1)
    for col_idx in range(1, len(headers1) + 1):
        cell = ws1.cell(row=1, column=col_idx)
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        cell.border = thin_border
    ws1.row_dimensions[1].height = 34

    for idx, comp in enumerate(companies_list, 1):
        eval_data = comp["eval"]
        yc_link = f"https://www.ycombinator.com/companies/{comp['slug']}"
        main_link = comp["website"] if comp["website"] else yc_link
        full_article = clean_no_hyphen_prose(comp["long_description"]) or clean_no_hyphen_prose(comp["one_liner"])
        one_liner_clean = clean_no_hyphen_prose(comp["one_liner"])

        row_vals = [
            idx,
            comp["name"],
            comp["batch"],
            eval_data["link_type"],
            yc_link,
            main_link,
            clean_no_hyphen_prose(comp["matched_query"]),
            one_liner_clean,
            full_article,
            eval_data["what_is_there"],
            eval_data["what_is_missing"],
            eval_data["use_cases"],
            eval_data["new_idea"],
        ]
        ws1.append(row_vals)
        r = idx + 1
        ws1.row_dimensions[r].height = 95
        is_direct = "Direct Core" in eval_data["link_type"]
        for c_idx in range(1, len(headers1) + 1):
            c = ws1.cell(row=r, column=c_idx)
            c.font = body_font
            c.alignment = wrap_top
            c.border = thin_border
            if is_direct and c_idx in (2, 4):
                c.fill = direct_fill
            if c_idx == 2:
                c.font = bold_font
            if c_idx in (5, 6):
                c.hyperlink = c.value
                c.font = link_font

    col_widths1 = [6, 22, 14, 28, 38, 34, 18, 35, 65, 45, 48, 24, 50]
    for i, w in enumerate(col_widths1, 1):
        ws1.column_dimensions[get_column_letter(i)].width = w
    ws1.freeze_panes = "C2"

    # ---------------------------------------------------------
    # SHEET 2: All 20 Unique NetShield Use Cases (1.0 & 2.0 FYP)
    # ---------------------------------------------------------
    ws2 = wb.create_sheet(title="NetShield 20 Unique Use Cases")
    headers2 = [
        "Use Case Code",
        "Project Phase",
        "Use Case Title (No Hyphens Plain English)",
        "Primary Actor",
        "Simple Easy to Understand Explanation (Zero Hyphens)",
        "Linked YC Startups and Benchmarks",
    ]
    ws2.append(headers2)
    for col_idx in range(1, len(headers2) + 1):
        cell = ws2.cell(row=1, column=col_idx)
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        cell.border = thin_border
    ws2.row_dimensions[1].height = 32

    for idx, uc in enumerate(ALL_20_NETSHIELD_USE_CASES, 1):
        r = idx + 1
        ws2.append([
            uc["code"],
            uc["phase"],
            clean_no_hyphen_prose(uc["name"]),
            clean_no_hyphen_prose(uc["actor"]),
            clean_no_hyphen_prose(uc["plain_explanation"]),
            clean_no_hyphen_prose(uc["yc_links"]),
        ])
        ws2.row_dimensions[r].height = 70
        is_fyp = "2.0" in uc["phase"]
        for c_idx in range(1, len(headers2) + 1):
            c = ws2.cell(row=r, column=c_idx)
            c.font = bold_font if c_idx in (1, 3) else body_font
            c.alignment = wrap_top
            c.border = thin_border
            if is_fyp:
                c.fill = direct_fill
            else:
                c.fill = sub_fill

    col_widths2 = [15, 26, 42, 28, 75, 40]
    for i, w in enumerate(col_widths2, 1):
        ws2.column_dimensions[get_column_letter(i)].width = w
    ws2.freeze_panes = "B2"

    # ---------------------------------------------------------
    # SHEET 3: Search Vector Telemetry & Summary
    # ---------------------------------------------------------
    ws3 = wb.create_sheet(title="YC Search Vector Stats")
    headers3 = ["Search Vector Keyword", "Total Matching Startups in YC Database", "Relevant Security and AI Hits Extracted"]
    ws3.append(headers3)
    for col_idx in range(1, 4):
        cell = ws3.cell(row=1, column=col_idx)
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        cell.border = thin_border
    for idx, (q, total, sampled) in enumerate(query_stats, 2):
        ws3.append([clean_no_hyphen_prose(q), total, sampled])
        for c_idx in range(1, 4):
            c = ws3.cell(row=idx, column=c_idx)
            c.font = body_font
            c.border = thin_border
    for i, w in enumerate([32, 38, 38], 1):
        ws3.column_dimensions[get_column_letter(i)].width = w

    wb.save(excel_path)


def main():
    queries = sys.argv[1:] if len(sys.argv) > 1 else SEARCH_VECTORS
    print("[*] NetShield YC Master Scout & Excel Builder starting...")
    app_id, api_key = fetch_yc_algolia_credentials()
    print(f"[+] Live YC Algolia App ID: {app_id}")

    raw_results = search_yc_algolia(app_id, api_key, queries, hits_per_page=15)

    seen_slugs = {}
    query_stats = []

    relevant_keywords = [
        "security", "secret", "key", "agent", "network", "firewall", "proxy",
        "exfiltration", "zero trust", "dns", "auth", "runtime", "threat",
        "cyber", "credential", "privilege", "compliance", "audit", "leak",
        "cost", "gateway", "packet", "monitor", "browser", "endpoint", "developer",
        "hack", "pentest", "enclave", "crypto", "identity", "access", "bot"
    ]

    for idx, res in enumerate(raw_results.get("results", [])):
        q = queries[idx]
        total_hits = res.get("nbHits", 0)
        hits = res.get("hits", [])
        kept_for_q = 0
        for h in hits:
            slug = h.get("slug")
            text_blob = (
                f"{h.get('name', '')} {h.get('one_liner', '')} "
                f"{h.get('long_description', '')} {' '.join(h.get('industries', []))}"
            ).lower()
            if any(rk in text_blob for rk in relevant_keywords):
                kept_for_q += 1
                if slug and slug not in seen_slugs:
                    comp_obj = {
                        "name": h.get("name") or slug,
                        "slug": slug,
                        "batch": h.get("batch") or "YC",
                        "one_liner": (h.get("one_liner") or "").strip(),
                        "long_description": (h.get("long_description") or "").strip(),
                        "website": (h.get("website") or "").strip() or f"https://www.ycombinator.com/companies/{slug}",
                        "industries": h.get("industries") or [],
                        "matched_query": q,
                    }
                    comp_obj["eval"] = evaluate_company_deep(comp_obj)
                    seen_slugs[slug] = comp_obj
        query_stats.append((q, total_hits, kept_for_q))

    # Sort so Direct Core Overlap comes first, then Direct Feature Overlap, then Indirect
    priority_order = {
        "Direct Core Overlap (High Priority YC Benchmark)": 0,
        "Direct Feature Overlap (Security and Infrastructure)": 1,
        "Indirect Ecosystem Link (Adjacent Agent or Cloud Tool)": 2,
    }
    companies_list = sorted(
        seen_slugs.values(),
        key=lambda x: (priority_order.get(x["eval"]["link_type"], 9), x["name"]),
    )

    base_dir = os.path.dirname(os.path.abspath(__file__))
    excel_path = os.path.join(base_dir, "NETSHIELD_YC_STARTUP_MASTER_MATRIX.xlsx")
    md_path = os.path.join(base_dir, "YC_BOT_DISCOVERY_REPORT.md")

    build_excel_workbook(companies_list, query_stats, excel_path)
    print(f"[+] Built Master Excel Workbook ({len(companies_list)} YC startups): {excel_path}")

    # Build Complete Markdown Report with ZERO hyphens in prose and FULL untruncated articles
    md_lines = [
        "# NetShield 1.0 and 2.0 Master Y Combinator Startup Matrix and Complete Article Encyclopedia",
        f"**Generated by:** `yc_idea_scout_bot.py`  ",
        f"**Timestamp:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}  ",
        f"**Total Unique Y Combinator Startups Indexed:** `{len(companies_list)}`  ",
        f"**Excel Workbook Companion:** `NETSHIELD_YC_STARTUP_MASTER_MATRIX.xlsx`  ",
        "",
        "## 1. All 20 Unique NetShield Use Cases (Plain English with Zero Hyphens)",
        "",
        "| Code | Phase | Use Case Name | Primary Actor | Simple Plain English Explanation | Linked YC Startups |",
        "|:---|:---|:---|:---|:---|:---|",
    ]
    for uc in ALL_20_NETSHIELD_USE_CASES:
        md_lines.append(
            f"| **{uc['code']}** | {uc['phase']} | **{clean_no_hyphen_prose(uc['name'])}** | "
            f"{clean_no_hyphen_prose(uc['actor'])} | {clean_no_hyphen_prose(uc['plain_explanation'])} | "
            f"{clean_no_hyphen_prose(uc['yc_links'])} |"
        )

    md_lines.extend([
        "",
        "## 2. Master Overview Table of All Discovered Y Combinator Startups",
        "",
        "| No | Startup | Batch | Link Classification | YC Official Link | Main Website | Mapped Use Cases |",
        "|:---:|:---|:---|:---|:---|:---|:---|",
    ])
    for idx, comp in enumerate(companies_list, 1):
        yc_url = f"https://www.ycombinator.com/companies/{comp['slug']}"
        main_url = comp["website"]
        md_lines.append(
            f"| {idx} | **{comp['name']}** | {comp['batch']} | {comp['eval']['link_type']} | "
            f"[YC Page]({yc_url}) | [Main Site]({main_url}) | `{comp['eval']['use_cases']}` |"
        )

    md_lines.extend([
        "",
        "## 3. Complete Untruncated Articles and Gap Analysis for Every Y Combinator Startup",
        "",
    ])

    for idx, comp in enumerate(companies_list, 1):
        yc_url = f"https://www.ycombinator.com/companies/{comp['slug']}"
        main_url = comp["website"]
        full_article = clean_no_hyphen_prose(comp["long_description"]) or clean_no_hyphen_prose(comp["one_liner"])
        one_liner_clean = clean_no_hyphen_prose(comp["one_liner"])
        ev = comp["eval"]
        md_lines.extend([
            f"### {idx}. {comp['name']} ({comp['batch']})",
            f"* **Classification:** {ev['link_type']}",
            f"* **Y Combinator Official Page:** {yc_url}",
            f"* **Main Startup Website:** {main_url}",
            f"* **Matched Search Keyword:** `{clean_no_hyphen_prose(comp['matched_query'])}`",
            f"* **One Liner Summary:** {one_liner_clean}",
            f"* **Complete Untruncated YC Page Article:** {full_article}",
            f"* **What Is There (Existing Startup Features):** {ev['what_is_there']}",
            f"* **What Is Missing (Blindspots and Gaps):** {ev['what_is_missing']}",
            f"* **Mapped NetShield Use Cases:** `{ev['use_cases']}`",
            f"* **New NetShield 2.0 FYP Idea Unlocked:** {ev['new_idea']}",
            "",
        ])

    with open(md_path, "w", encoding="utf-8") as f:
        f.write("\n".join(md_lines))

    print(f"[+] Built Complete Markdown Report: {md_path}")


if __name__ == "__main__":
    main()
