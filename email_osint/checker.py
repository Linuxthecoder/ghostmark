import requests
from typing import Dict, List
from colorama import Fore, Style
from .mx_utils import validate_email_domain

class EmailOSINT:
    def __init__(self, hibp_api_key: str = None):
        self.hibp_api_key = hibp_api_key
        self.headers = {
            "User-Agent": "OSINT-Tool-User-Agent",
            "hibp-api-key": hibp_api_key if hibp_api_key else ""
        }

    def check_leakcheck(self, email: str) -> Dict:
        """Check LeakCheck.io (Free alternative)."""
        url = f"https://leakcheck.io/api/public?check={email}"
        try:
            response = requests.get(url, timeout=10)
            if response.status_code == 200:
                return response.json()
        except:
            pass
        return {"success": False}

    def check_breaches(self, email: str) -> List[Dict]:
        """Check HaveIBeenPwned API for breaches."""
        if not self.hibp_api_key:
            return [{"name": "API Key Missing"}]
        
        url = f"https://haveibeenpwned.com/api/v3/breachedaccount/{email}"
        try:
            response = requests.get(url, headers=self.headers, timeout=10)
            if response.status_code == 200:
                return response.json()
            elif response.status_code == 404:
                return []
            else:
                return [{"error": f"API Error: {response.status_code}"}]
        except Exception as e:
            return [{"error": str(e)}]

    def check_gravatar(self, email: str) -> Dict:
        """Check if email has a Gravatar profile (free check)."""
        import hashlib
        email_hash = hashlib.md5(email.lower().encode()).hexdigest()
        url = f"https://www.gravatar.com/{email_hash}.json"
        try:
            response = requests.get(url, timeout=5)
            if response.status_code == 200:
                data = response.json()
                entry = data.get("entry", [{}])[0]
                return {
                    "found": True,
                    "username": entry.get("preferredUsername"),
                    "profile_url": f"https://gravatar.com/{entry.get('preferredUsername')}"
                }
        except:
            pass
        return {"found": False}

    def run(self, email: str):
        print(f"\n{Fore.CYAN}[*] Analyzing email: {Fore.YELLOW}{email}{Style.RESET_ALL}")
        
        # 1. Validate MX
        print(f"{Fore.CYAN}[*] Validating MX records...")
        domain_info = validate_email_domain(email)
        if domain_info["is_valid_domain"]:
            print(f"{Fore.GREEN}[+] Domain {domain_info['domain']} is valid. MX Records: {', '.join(domain_info['mx_records'])}")
        else:
            print(f"{Fore.RED}[-] Domain {domain_info.get('domain', 'unknown')} has no MX records.")

        # 2. Free Social Discovery (Gravatar)
        print(f"{Fore.CYAN}[*] Searching for linked profiles (Free check)...")
        grav = self.check_gravatar(email)
        if grav["found"]:
            print(f"{Fore.GREEN}[+] Found Gravatar Profile: {grav['profile_url']}")
            if grav["username"]:
                print(f"{Fore.YELLOW}[!] Linked Username: {grav['username']}")
        else:
            print(f"{Fore.YELLOW}[-] No public Gravatar profile found.")

        # 3. Breach Check (Free + Paid)
        print(f"{Fore.CYAN}[*] Checking for data breaches...")
        
        # Free Fallback (LeakCheck.io)
        lc_results = self.check_leakcheck(email)
        if lc_results.get("success") and lc_results.get("found", 0) > 0:
            print(f"{Fore.RED}[!] LeakCheck.io: Found in {lc_results['found']} sources!")
            for source in lc_results.get("sources", []):
                print(f"    - {source}")
        else:
            print(f"{Fore.GREEN}[+] No immediate matches in LeakCheck (Free database).")

        # Paid/API Check (HIBP)
        breaches = self.check_breaches(email)
        if breaches and isinstance(breaches[0], dict) and breaches[0].get("name") == "API Key Missing":
             print(f"{Fore.YELLOW}[!] HIBP Check skipped (No API Key provided).")
             print(f"{Fore.CYAN}[*] Tip: Use --hibp <YOUR_KEY> to see breach details.")
        elif breaches:
            print(f"{Fore.RED}[!] Found in {len(breaches)} breaches!")
            for b in breaches:
                if isinstance(b, dict):
                    print(f"    - {b.get('Name', 'Unknown')}")
        else:
            print(f"{Fore.GREEN}[+] No breaches found in HIBP database.")
            
        # 4. Suggest Username Hunter
        username = email.split("@")[0]
        print(f"\n{Fore.CYAN}[*] Suggested: Hunt for username '{Fore.YELLOW}{username}{Fore.CYAN}' across 30+ sites.")
