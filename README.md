# PhishGuard AZ  
**Azərbaycan Bankları üçün ML əsaslı Fişinq Domain Monitorinq və Bloklama Sistemi**

[![Python](https://img.shields.io/badge/Python-3.9%2B-blue)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Docker](https://img.shields.io/badge/Docker-Supported-blue)](https://www.docker.com/)
[![Telegram Bot](https://img.shields.io/badge/Report-Telegram-green)](https://t.me/PhishGuardAZ_Bot)

---

## Məqsəd
Rəsmi bank domainlərinin (`kapitalbank.az`, `pashabank.az`) **saxta (fake) alternativlərinin** avtomatik aşkarlanması, **ML ilə fişinq təhlili**, **DNS səviyyəsində bloklanması** və **Telegram ilə real-time report**.

---

## Xüsusiyyətlər

| Funksiya | Status |
|--------|--------|
| CRT.sh ilə yeni SSL domainlərin monitorinqi | Done |
| Typosquatting & Homoglif generator | Done |
| PhishTank ilə ML təlimi (XGBoost) | Done |
| Avtomatik DNS RPZ bloklama | Done |
| Telegram ilə anlıq report | Done |
| Docker ilə asan deploy | Done |
| Hər 6 saatda tarama + hər gün model yenilənməsi | Done |

---

## Quraşdırma (Addım-addım)

### 1. Reponu klonla
```bash
git clone https://github.com/yourusername/phishguard-az.git
cd phishguard-az
