# blocker.py
def block_domain_rpz(domain, rpz_file):
    entry = f"{domain} CNAME .\n*.{domain} CNAME .\n"
    with open(rpz_file, 'a') as f:
        f.write(entry)
    print(f"Bloklandı: {domain}")

def block_domain(domain):
    block_domain_rpz(domain, "phish.rpz")