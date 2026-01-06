# -*- coding: utf-8 -*-
# FILE: iot_core.py
# PURPOSE: Masscan Execution and Parsing Logic

import subprocess
import os
import sys
import shutil
import re
from iot_config import *

class ScannerEngine:
    def __init__(self):
        self.check_dependencies()
        self.interface = self.detect_interface()

    def check_dependencies(self):
        """Masscan aur Nmap ka presence check karta hai."""
        missing = []
        if not shutil.which("masscan"): missing.append("masscan")
        if not shutil.which("nmap"): missing.append("nmap")
        
        if missing:
            print(f"{UI.R}[!] Error: Missing tools: {', '.join(missing)}{UI.RESET}")
            print(f"{UI.Y}[i] Please install them (sudo apt install masscan nmap){UI.RESET}")
            sys.exit(1)

    def detect_interface(self):
        """Active network interface detect karta hai."""
        try:
            # Route to Google DNS se interface nikalte hain
            result = subprocess.check_output("ip route get 8.8.8.8", shell=True).decode()
            match = re.search(r"dev\s+(\S+)", result)
            if match:
                return match.group(1)
        except Exception:
            pass
        return "eth0" # Fallback

    def run_masscan(self, target_range):
        """
        Phase 1: Masscan chalata hai aur result file banata hai.
        """
        output_file = "masscan_results.txt"
        
        print(f"\n{UI.C}[*] Phase 1: Masscan Started on {target_range} (Rate: {MASSCAN_RATE})...{UI.RESET}")
        
        # -oL format parse karna aasan hota hai
        cmd = f"masscan -p{TARGET_PORTS} {target_range} --rate={MASSCAN_RATE} -e {self.interface} -oL {output_file}"
        
        try:
            # Run command. stderr remove kar diya taaki error dikhe agar masscan fail ho.
            subprocess.run(cmd, shell=True, check=True)
        except subprocess.CalledProcessError:
            print(f"{UI.R}[!] Masscan failed. Are you root? Check interface or arguments.{UI.RESET}")
            return None

        return output_file

    def parse_masscan_results(self, filename):
        """
        Masscan ke output file ko padhkar Dictionary banata hai.
        Format: { '192.168.1.10': ['80', '445'], ... }
        """
        if not os.path.exists(filename):
            return {}

        targets_map = {}
        
        with open(filename, 'r') as f:
            for line in f:
                # Format example: open tcp 80 192.168.1.5 161616...
                if line.startswith("open"):
                    parts = line.split()
                    if len(parts) >= 4:
                        proto = parts[1] # tcp/udp
                        port = parts[2]
                        ip = parts[3]
                        
                        if ip not in targets_map:
                            targets_map[ip] = []
                        targets_map[ip].append(port)
        
        # Cleanup temp file
        os.remove(filename)
        return targets_map
