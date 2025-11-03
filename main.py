# main.py
import yaml
import schedule
import time
from scanner import scan_crtsh, get_whois_age
from generator import generate_typos
from ml_model import predict_phishing, official_domains
from blocker import block_domain
from reporter import send_report
import os
from train_model import load_config

# Model faylı yoxdursa və ya köhnədirsə → yenidən təlim et
model_path = "models/phishing_model.pkl"
if not os.path.exists(model_path) or os.path.getmtime(model_path) < time.time() - 86400:
    print("Model köhnədir və ya yoxdur. Yenidən təlim edilir...")
    import subprocess
    subprocess.run(["python", "train_model.py"])
with open("config.yaml") as f:
    config = yaml.safe_load(f)

official_domains = config['official_domains']
known_fakes = config['known_fakes']

def full_scan():
    print(f"[{time.strftime('%H:%M')}] Tarama başladı...")
    all_candidates = set()

    # 1. Rəsmi domainlər üçün CRT.sh
    for dom in official_domains:
        all_candidates.update(scan_crtsh(dom))

    # 2. Əvvəlki fake-lər üçün variantlar
    for fake in known_fakes:
        all_candidates.update(generate_typos(fake))

    # 3. ML ilə yoxla
    for domain in all_candidates:
        if domain in official_domains: continue
        score = predict_phishing(domain)
        if score > 0:
            print(f"FIŞİNQ: {domain} ({score:.2%})")
            block_domain(domain)
            original = min(official_domains, key=lambda x: distance(domain, x))
            send_report(domain, score, original)

# İlk işə düşəndə
full_scan()

# Hər 6 saatda
schedule.every(config['scan_interval_hours']).hours.do(full_scan)

print("PhishGuard AZ işə düşdü. Monitorinq davam edir...")
while True:
    schedule.run_pending()
    time.sleep(60)

# main.py-yə əlavə (full_scan funksiyasından sonra)
def update_phishtank_and_retrain():
    config = load_config()
    download_phishtank(config["phishtank"]["app_key"])
    # Yenə təlim
    import subprocess
    subprocess.run(["python", "train_model.py"])

schedule.every().day.at("02:00").do(update_phishtank_and_retrain)