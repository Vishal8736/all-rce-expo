# -*- coding: utf-8 -*-
# FILE: iot_config.py
# PURPOSE: Configuration settings with STEALTH Modes

from colorama import Fore, Style

# --- UI COLORS ---
class UI:
    G = Fore.GREEN + Style.BRIGHT
    C = Fore.CYAN + Style.BRIGHT
    Y = Fore.YELLOW + Style.BRIGHT
    R = Fore.RED + Style.BRIGHT
    W = Fore.WHITE + Style.BRIGHT
    RESET = Style.RESET_ALL

# --- SCANNER SETTINGS ---
MASSCAN_RATE = "1000"
INTERFACE = "eth0"

# --- TARGET PORTS ---
TARGET_PORTS = "21,22,23,25,53,80,110,111,135,139,143,161,389,443,445,993,995,1433,1521,3306,3389,5432,5900,6379,8000,8080,8443,8888,9000,9200,27017"

# --- NMAP BASE SETTINGS ---
# Base arguments (Hum inme stealth flags dynamic tarike se jodenge)
NMAP_BASE_ARGS = "-sV -Pn --script-timeout 60s"

# --- AUTONOMOUS STEALTH STRATEGIES ---
# Yeh alag-alag tarike hain firewall ko bypass karne ke
STEALTH_PROFILES = [
    # Profile 1: Decoys (Fake IPs create karta hai)
    "-D RND:10 -sS", 
    
    # Profile 2: Fragmentation (Packets tod deta hai)
    "-f --mtu 24", 
    
    # Profile 3: Source Port Spoofing (DNS traffic hone ka naatak)
    "--source-port 53 -g 53",
    
    # Profile 4: Slow & Silent (IDS evade karne ke liye)
    "-T2 --max-retries 2",
]

# --- NSE EVASION SCRIPTS ---
# Vulnerability ke saath-saath firewall bypass scripts bhi chalengi
NSE_SCRIPTS = "--script=vuln,http-waf-fingerprint,firewall-bypass"
