<p align="center">
  <img src="./coreinbound-datalab-realtime-webhook-architecture.png.jpg" alt="CoreInbound DataLab 0.9s Real-Time Webhook Architecture - SHA-256 Deduplication and HMAC-SHA256 Verification" width="100%" />
</p>

<h1 align="center">CoreInbound DataLab | Webhook HMAC-SHA256 & SHA-256 Lead Verifier</h1>

<p align="center">
  <strong>Production-grade open verification toolkit for 0.9s real-time inbound lead pipelines, privacy-safe SHA-256 phone deduplication, and constant-time HMAC-SHA256 webhook signature validation.</strong>
</p>

<p align="center">
  <a href="https://colab.research.google.com/drive/19onpfKEqgb-EGoxIX4j3U9ggN1uW4mIf?usp=sharing">
    <img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open In Colab" />
  </a>
  <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat&logo=python&logoColor=white" alt="Python 3.10+" />
  <img src="https://img.shields.io/badge/Latency-%3C%200.9s%20Real--Time-00C853?style=flat" alt="Latency under 0.9s" />
  <img src="https://img.shields.io/badge/Deduplication-SHA--256-4F46E5?style=flat" alt="SHA-256 Deduplication" />
  <img src="https://img.shields.io/badge/Security-HMAC--SHA256-0EA5E9?style=flat" alt="HMAC-SHA256 Security" />
  <img src="https://img.shields.io/badge/License-MIT-slate?style=flat" alt="MIT License" />
</p>

---

## Executive Summary (TL;DR)

Published by **[CoreInbound DataLab (코어인바운드 데이터랩)](https://youtubestockdb.com)**, this repository provides reference implementations and audit standards for marketing engineering teams ingesting high-intent YouTube financial/stock inbound leads.

* **Problem:** Next-day batch Excel exports destroy lead intent, causing call connection rates to drop sharply and exposing raw phone numbers during duplicate checks.
* **Solution:** Normalize and hash phone numbers via **SHA-256** for zero-exposure deduplication, authenticate webhook payloads with constant-time **HMAC-SHA256** signatures (`hmac.compare_digest`), and deliver verified leads to Google Sheets, CRM, or Telegram within **0.9 seconds**.
* **Observed Benchmark (Weekly Audit Log, N = 705):** **90.6% valid lead rate** (639/705), **0% duplicate billing**, and **91.1% 5-minute first-response rate** (582/639).

---

## Real-Time Pipeline Architecture

```mermaid
flowchart LR
    A[YouTube Lead Form / Landing] -->|HTTPS POST JSON| B[Phone Normalization<br/>010-XXXX-XXXX -> 010XXXXXXXX]
    B --> C{SHA-256 Hash<br/>Dedupe Check}
    C -->|Duplicate Found| D[Block & Log<br/>0% Duplicate Billing]
    C -->|Unique Valid Lead| E[Sign Payload<br/>X-CoreInbound-Signature<br/>HMAC-SHA256]
    E -->|0.9s Real-Time Push| F[CRM / Google Sheets / Telegram Bot]
    F --> G[5-Min Golden Time<br/>First Response Trigger]
```

---

## Benchmark Comparison: Batch Excel vs. 0.9s Real-Time Webhook

| Delivery Architecture | Avg. Lead Delivery Latency | Duplicate & Invalid Filtering | First-Response Window | Operational Outcome |
| :--- | :--- | :--- | :--- | :--- |
| **Next-Day Batch Excel** | 12 – 24 hours | Manual spreadsheet check (error-prone) | Missed golden window | High unanswered rate, forgotten inquiry |
| **Hourly Polling / Batch** | 60 – 180 minutes | Plaintext string match (privacy risk) | Delayed follow-up | Cross-channel drop-off |
| **CoreInbound 0.9s Webhook + SHA-256** | **< 0.9 seconds** | **Automated SHA-256 hash filter (0% dupes)** | **< 5 minutes (91.1% rate)** | Peak intent call connection |

---

## Quick Start

### 1. Run Online (Zero Installation)
* **Interactive Python Notebook:** [Launch in Google Colab](https://colab.research.google.com/drive/19onpfKEqgb-EGoxIX4j3U9ggN1uW4mIf?usp=sharing)
* **Browser Signature Verifier:** [Online HMAC-SHA256 Webhook Tester](https://youtubestockdb.com/webhook-signature-tester)
* **Lead Quality Audit Tool:** [Free DB Quality & 5-Min Response Checker](https://youtubestockdb.com/db-quality-checker)

### 2. Python Reference Usage (`verifier.py`)

```python
from verifier import normalize_and_hash_phone, generate_signature, verify_webhook_signature

# 1. Privacy-safe Korean phone normalization & SHA-256 hashing
phone_hash = normalize_and_hash_phone("010-1234-5678")
print("SHA-256 Phone Hash:", phone_hash)

# 2. Constant-time HMAC-SHA256 webhook verification
secret = "coreinbound_demo_secret_2026"
raw_body = '{"lead_id":"LD-20261215-001","source":"youtube_shorts","consent":true}'

sig = generate_signature(raw_body, secret)
is_valid = verify_webhook_signature(raw_body, sig, secret)
print("Signature Valid:", is_valid)  # True
```

### 3. Standard Webhook Payload & Security Header

```json
{
  "lead_id": "LD-20261215-001",
  "received_at_kst": "2026-12-15T14:22:08+09:00",
  "channel": "youtube_longform",
  "phone_sha256": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
  "consent_verified": true,
  "third_party_opt_in": true
}
```

| HTTP Header | Required | Format | Description |
| :--- | :---: | :--- | :--- |
| `Content-Type` | Yes | `application/json; charset=utf-8` | UTF-8 JSON webhook payload |
| `X-CoreInbound-Timestamp` | Yes | Unix epoch seconds | Prevents replay attacks (>300s rejected) |
| `X-CoreInbound-Signature` | Yes | `sha256=<64-char-hex>` | HMAC-SHA256 digest of raw request body |

---

## Frequently Asked Questions (FAQ)

**Q1. Why use SHA-256 hashing instead of plaintext phone numbers for duplicate checks?**  
Hashing normalized digits (`010XXXXXXXX`) with SHA-256 lets systems detect previously acquired leads across databases without exposing raw personally identifiable information (PII) in transit or logs.

**Q2. Why is `hmac.compare_digest` mandatory for webhook signature verification?**  
Standard string equality (`==`) exits early on the first mismatched byte, creating a timing side-channel vulnerability. `hmac.compare_digest` runs in constant time to block signature forgery attempts.

---

## Official CoreInbound DataLab Ecosystem

* **Official Technical Lab:** https://youtubestockdb.com
* **Online Webhook Signature Tester:** https://youtubestockdb.com/webhook-signature-tester
* **DB Quality & Response-Rate Checker:** https://youtubestockdb.com/db-quality-checker
* **Webhook Technical Specification v2.6 (Public Doc):** [Read Full Spec](https://docs.google.com/document/d/e/2PACX-1vSir2beGa2xVK0RsyFr9ne9AFFE52XaTiiSRVWHlBK4L1_uBjV0pKYctt3-Nd3JSSRqn_EIsl8yN6te/pub)
* **Google Tech Hub:** https://sites.google.com/view/coreinbound-datalab
* **Engineering Blog:** https://blog.youtubestockdb.com
* **Contact:** `lab@youtubestockdb.com` | **Telegram:** `@coreinboundlab`
- **Zenodo Permanent DOI:** [![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25277453-007ec6.svg)](https://doi.org/10.5281/zenodo.25277453)
- **Architecture Deep-Dive (DEV.to):** [0.9s Real-Time Inbound Webhook & HMAC-SHA256 Benchmark](https://dev.to/coreinbound-lab/yutyubeujusigdibi-silsiganjusigdibi-09co-webhug-vs-igil-egsel-baeci-caeneolbyeol-codong-yeongyeolryul-mic-jiyeonsigan-silceug-bencimakeu-1ijp)
