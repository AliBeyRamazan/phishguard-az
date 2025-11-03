# scanner.py
import requests
import whois
import time

def scan_crtsh(domain):
    url = f"https://crt.sh/?q=%25.{domain}&output=json"
    try:
        r = requests.get(url, timeout=10)
        data = r.json()
        return [entry['name_value'].strip().lower() for entry in data]
    except:
        return []

def get_whois_age(domain):
    try:
        w = whois.whois(domain)
        created = w.creation_date
        if isinstance(created, list): created = created[0]
        return (time.time() - created.timestamp()) / 86400 if created else 0
    except:
        return 0