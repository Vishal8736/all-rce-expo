# -*- coding: utf-8 -*-
# FILE: vuln_scanner.py
# PURPOSE: Autonomous Stealth Nmap Wrapper

import subprocess
import os
import random  # Random selection ke liye
from iot_config import *

class VulnHunter:
    def scan_target(self, ip, ports_list):
        """
        Phase 2: Nmap with Autonomous Stealth Logic.
        """
        ports_str = ",".join(ports_list)
        report_file = f"nmap_report_{ip}.txt"
        
        # 1. Select Random Stealth Profile (Autonomous Decision)
        stealth_mode = random.choice(STEALTH_PROFILES)
        
        print(f"{UI.Y}[*] Targeting {ip} | Mode: {stealth_mode} | Ports: {len(ports_list)}{UI.RESET}")
        
        # 2. Command Construction
        # Command: nmap [BASE] [STEALTH_FLAGS] [SCRIPTS] -p[PORTS] [IP]
        cmd = f"nmap {NMAP_BASE_ARGS} {stealth_mode} {NSE_SCRIPTS} -p{ports_str} {ip} -oN {report_file}"
        
        try:
            # Shell=True security risk ho sakta hai agar input sanitize na ho, 
            # par yahan input humare code se aa raha hai isliye safe hai.
            subprocess.run(cmd, shell=True, check=True)
            self.analyze_report(report_file, ip)
        except subprocess.CalledProcessError:
            print(f"{UI.R}[!] Scan Interrupted or Failed on {ip}{UI.RESET}")
        except Exception as e:
            print(f"{UI.R}[!] Unexpected Error: {e}{UI.RESET}")

    def analyze_report(self, filename, ip):
        """
        Keywords check karta hai vulnerability ke liye.
        """
        # Thode aur keywords add kiye hain WAF/Firewall detection ke liye
        keywords = ["VULNERABLE", "Exploit", "RCE", "CVE-", "Command Execution", "WAF detected", "Firewall"]
        found_vuln = False
        
        if os.path.exists(filename):
            with open(filename, 'r') as f:
                content = f.read()
                for key in keywords:
                    if key.lower() in content.lower():
                        found_vuln = True
                        print(f"{UI.R}[!!!] CRITICAL: {key} detected on {ip}!{UI.RESET}")
                        break
            
            if found_vuln:
                print(f"{UI.G}[+] Detail Report saved: {filename}{UI.RESET}")
            else:
                # Agar kuch nahi mila to cleanup kar sakte hain
                # os.remove(filename)
                print(f"{UI.C}[i] Clean. No critical vulnerabilities found.{UI.RESET}")
