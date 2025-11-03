# download_phishtank.py
import requests
import bz2
import json
import pandas as pd
import yaml
import time
from pathlib import Path

def load_config():
    with open("config.yaml", "r") as f:
        return yaml.safe_load(f)

def download_phishtank(app_key, format_file="json.bz2"):
    base_url = f"http://data.phishtank.com/data/{app_key}/online-valid.{format_file}"
    headers = {"User-Agent": "PhishGuardAZ/1.0 (security-tool)"}
    
    print(f"PhishTank dataset yüklənir: {base_url}")
    response = requests.get(base_url, headers=headers, stream=True)
    
    if response.status_code != 200:
        raise Exception(f"İstəqəsiz cavab: {response.status_code}")
    
    # .bz2 dekompress et
    with bz2.open(response.raw, "rt", encoding="utf-8") as f:
        data = json.load(f)
    
    # DataFrame-ə çevir (yalnız URL və label)
    df = pd.DataFrame([{
        "domain": entry["url"].replace("http://", "").replace("https://", "").split("/")[0],
        "label": 1  # Phishing
    } for entry in data])
    
    # Unikal domainlər
    df = df.drop_duplicates(subset=["domain"])
    df.to_csv("data/phishtank_phishing.csv", index=False)
    
    print(f"Yükləndi: {len(df)} phishing domain")
    return df

if __name__ == "__main__":
    config = load_config()
    app_key = config["phishtank"]["app_key"]
    download_phishtank(app_key)