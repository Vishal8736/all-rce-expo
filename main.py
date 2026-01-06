# -*- coding: utf-8 -*-
# FILE: main.py
# PURPOSE: Main Entry Point

import sys
import os
from iot_config import UI
from iot_core import ScannerEngine
from vuln_scanner import VulnHunter

def print_banner():
    os.system('clear')
    print(f"{UI.G}")
    print("==========================================")
    print("    IOT-RADAR & VULN HUNTER BRIDGE")
    print("    Workflow: Masscan -> Filter -> Nmap")
    print("==========================================")
    print(f"{UI.RESET}")

def check_root():
    if os.geteuid() != 0:
        print(f"{UI.R}[!] This tool requires ROOT privileges (sudo).{UI.RESET}")
        sys.exit(1)

def main():
    print_banner()
    check_root()
    
    # 1. User Input (Target Range)
    if len(sys.argv) < 2:
        print(f"{UI.Y}Usage: sudo python3 main.py <IP_RANGE/CIDR>{UI.RESET}")
        print(f"{UI.C}Example: sudo python3 main.py 192.168.1.0/24{UI.RESET}")
        sys.exit(1)
        
    target = sys.argv[1]
    
    # Initialize Engines
    engine = ScannerEngine()
    hunter = VulnHunter()
    
    # 2. Run Masscan
    results_file = engine.run_masscan(target)
    
    if not results_file:
        sys.exit(1)
        
    # 3. Parse Results
    targets_found = engine.parse_masscan_results(results_file)
    
    total_hosts = len(targets_found)
    print(f"\n{UI.G}[+] Masscan Complete. Found {total_hosts} alive hosts with open ports.{UI.RESET}")
    print(f"{UI.C}--------------------------------------------------{UI.RESET}")

    if total_hosts == 0:
        print(f"{UI.R}[!] No targets found. Exiting.{UI.RESET}")
        sys.exit(0)

    # 4. Handover to Nmap (Bridge)
    for ip, ports in targets_found.items():
        print(f"\n{UI.W}>>> Targeting: {ip} | Ports: {len(ports)} detected.{UI.RESET}")
        hunter.scan_target(ip, ports)

    print(f"\n{UI.G}[SUCCESS] All Scanning Cycles Completed.{UI.RESET}")

if __name__ == "__main__":
    main()
