"""
Honeypot Threat Intelligence Analytics Runner
Parses honeypot JSON log events, extracts attacker IPs, credential dictionaries, and captured command payloads.
"""

import sys
import os
import json
from collections import defaultdict

# Force UTF-8 stdout encoding for Windows terminal compatibility
if sys.stdout.encoding != 'utf-8':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except AttributeError:
        pass

def analyze_honeypot_logs(log_path):
    print(f"\n[+] Analyzing Honeypot Telemetry Log: {log_path}...")
    
    if not os.path.exists(log_path):
        print(f"[X] Log file not found: {log_path}")
        return

    with open(log_path, "r", encoding="utf-8") as f:
        events = json.load(f)

    ip_counts = defaultdict(int)
    attempted_passwords = []
    executed_commands = []

    for ev in events:
        ip = ev.get("src_ip", "Unknown")
        ip_counts[ip] += 1
        
        if ev.get("eventid") == "cowrie.login.failed" or ev.get("eventid") == "cowrie.login.success":
            attempted_passwords.append(ev.get("password"))
        elif ev.get("eventid") == "cowrie.command.input":
            executed_commands.append(ev.get("input"))

    print("\n  [📊 THREAT INTELLIGENCE SUMMARY]")
    print(f"  • Total Telemetry Events Captured: {len(events)}")
    for ip, count in ip_counts.items():
        print(f"  • Attacker IP Origin: {ip} (Events: {count})")

    print("\n  [🔑 CREDENTIAL DICTIONARY SPRAYED]")
    for pwd in set(attempted_passwords):
        print(f"  • Password Attempt: '{pwd}'")

    print("\n  [⚠️ CAPTURED ATTACKER KEYSTROKES & COMMANDS]")
    for cmd in executed_commands:
        print(f"  • Executed Command: {cmd}")

if __name__ == "__main__":
    print("==================================================================")
    print("   🍯 HONEYPOT THREAT INTELLIGENCE ANALYTICS RUNNER")
    print("==================================================================")
    
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    log_path = os.path.join(base_dir, "logs", "sample_cowrie.json")
    
    analyze_honeypot_logs(log_path)
    
    print("\n==================================================================")
    print("[SUCCESS] Threat Intelligence Analysis Complete.")
    print("==================================================================")
