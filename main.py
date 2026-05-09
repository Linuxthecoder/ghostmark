#!/usr/bin/env python3
import argparse
import sys
import os
from colorama import Fore, Style, init
from username_hunter.hunter import UsernameHunter
from email_osint.checker import EmailOSINT

init(autoreset=True)

BANNER = fr"""
{Fore.RED}   ________  ______  ___________________  ___  ___    ____  __ __
{Fore.RED}  / ____/ / / / __ \/ ___/_  __/ ____/  |/  / /   |  / __ \/ //_/
{Fore.YELLOW} / / __/ /_/ / / / /\__ \ / / / __/ / /|_/ / / /| | / /_/ / ,<   
{Fore.YELLOW}/ /_/ / __  / /_/ /___/ // / / /___/ /  / / / ___ |/ _, _/ /| |  
{Fore.CYAN}\____/_/ /_/\____//____//_/ /_____/_/  /_/ /_/  |_/_/ |_/_/ |_|  

{Fore.CYAN}    Username Hunter & Email Analyzer - v1.0
{Fore.GREEN}    Developed by: {Fore.WHITE}Bytespecter
{Fore.GREEN}    GitHub: {Fore.BLUE}https://github.com/Linuxthecoder
{Style.RESET_ALL}
"""

def main():
    print(BANNER)
    
    parser = argparse.ArgumentParser(description="OSINT Tools: Username Hunter & Email Analyzer")
    parser.add_argument("-u", "--username", help="Username to hunt across 30+ sites")
    parser.add_argument("-e", "--email", help="Email to analyze for breaches and MX validity")
    parser.add_argument("-a", "--api", "--hibp", dest="hibp", 
                        default=os.environ.get("HIBP_API_KEY"),
                        help="HaveIBeenPwned API Key (can also be set via HIBP_API_KEY env var)")
    
    if len(sys.argv) == 1:
        parser.print_help()
        sys.exit(1)
        
    args = parser.parse_args()
    
    if args.username:
        hunter = UsernameHunter("username_hunter/sites.json")
        hunter.hunt(args.username)
        
    if args.email:
        checker = EmailOSINT(hibp_api_key=args.hibp)
        checker.run(args.email)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n{Fore.RED}[!] Operation cancelled by user.")
        sys.exit(1)
    except Exception as e:
        print(f"\n{Fore.RED}[!] An error occurred: {e}")
        sys.exit(1)
