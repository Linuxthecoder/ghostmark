import dns.resolver
from typing import List, Dict

def get_mx_records(domain: str) -> List[str]:
    try:
        records = dns.resolver.resolve(domain, 'MX')
        return [str(r.exchange).strip('.') for r in records]
    except Exception:
        return []

def validate_email_domain(email: str) -> Dict:
    if "@" not in email:
        return {"valid": False, "error": "Invalid email format"}
    
    domain = email.split("@")[-1]
    mx_records = get_mx_records(domain)
    
    return {
        "domain": domain,
        "mx_records": mx_records,
        "is_valid_domain": len(mx_records) > 0
    }
