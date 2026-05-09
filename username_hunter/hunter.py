import requests
import json
import os
import concurrent.futures
from typing import List, Dict
from colorama import Fore, Style, init

init(autoreset=True)

class UsernameHunter:
    def __init__(self, sites_file: str):
        self.sites_file = sites_file
        self.sites = self._load_sites()
        self.headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36"
        }

    def _load_sites(self) -> List[Dict]:
        if not os.path.exists(self.sites_file):
            return []
        with open(self.sites_file, "r") as f:
            return json.load(f)

    def check_site(self, site: Dict, username: str) -> Dict:
        url = site["url"].format(username=username)
        try:
            response = requests.get(url, headers=self.headers, timeout=5, allow_redirects=True)
            status = response.status_code
            text = response.text
            
            exists = False
            if "error_code" in site:
                if status != site["error_code"]:
                    exists = True
            elif "error_msg" in site:
                if site["error_msg"] not in text:
                    exists = True
            
            if exists:
                return {"name": site["name"], "url": url, "status": "Found"}
            else:
                return {"name": site["name"], "url": url, "status": "Not Found"}

        except Exception as e:
            return {"name": site["name"], "url": url, "status": f"Error"}

    def hunt(self, username: str):
        print(f"\n{Fore.CYAN}[*] Hunting for username: {Fore.YELLOW}{username}{Style.RESET_ALL}")
        print(f"{Fore.CYAN}[*] Checking {len(self.sites)} sites...\n")

        with concurrent.futures.ThreadPoolExecutor(max_workers=20) as executor:
            future_to_site = {executor.submit(self.check_site, site, username): site for site in self.sites}
            
            found_count = 0
            for future in concurrent.futures.as_completed(future_to_site):
                result = future.result()
                if result["status"] == "Found":
                    print(f"{Fore.GREEN}[+] {result['name']}: {result['url']}")
                    found_count += 1
            
            print(f"\n{Fore.CYAN}[*] Search complete. Found in {Fore.YELLOW}{found_count}{Fore.CYAN} sites.")
