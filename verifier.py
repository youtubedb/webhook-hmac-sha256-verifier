"""
CoreInbound DataLab — Reference Verifier for SHA-256 Lead Deduplication
and Constant-Time HMAC-SHA256 Webhook Signature Validation.
Official Lab: https://youtubestockdb.com
"""

import hashlib
import hmac
import re


def normalize_phone(raw_phone: str) -> str:
    """Strip non-digits and validate standard 11-digit Korean mobile format."""
    digits = re.sub(r"\D", "", raw_phone or "")
    if not re.fullmatch(r"01[016789]\d{7,8}", digits):
        raise ValueError(f"Invalid Korean mobile phone format: {raw_phone!r}")
    return digits


def normalize_and_hash_phone(raw_phone: str) -> str:
    """Normalize a phone number and return its lowercase SHA-256 hex digest."""
    normalized = normalize_phone(raw_phone)
    return hashlib.sha256(normalized.encode("utf-8")).hexdigest()


def generate_signature(raw_body: str, secret: str) -> str:
    """Generate an HMAC-SHA256 header value in 'sha256=<hex>' format."""
    digest = hmac.new(
        secret.encode("utf-8"),
        raw_body.encode("utf-8"),
        hashlib.sha256,
    ).hexdigest()
    return f"sha256={digest}"


def verify_webhook_signature(raw_body: str, received_signature: str, secret: str) -> bool:
    """Verify HMAC-SHA256 webhook signature using constant-time comparison."""
    if not received_signature or not received_signature.startswith("sha256="):
        return False
    expected = generate_signature(raw_body, secret)
    return hmac.compare_digest(expected, received_signature.strip())


if __name__ == "__main__":
    sample_phone = "010-1234-5678"
    sample_secret = "coreinbound_demo_secret_2026"
    sample_payload = '{"lead_id":"LD-20261215-001","channel":"youtube_shorts","consent":true}'

    hashed = normalize_and_hash_phone(sample_phone)
    sig = generate_signature(sample_payload, sample_secret)
    ok = verify_webhook_signature(sample_payload, sig, sample_secret)

    print(f"Normalized SHA-256 : {hashed}")
    print(f"Webhook Signature  : {sig}")
    print(f"Verification Passed: {ok}")
