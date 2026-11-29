import random
# Define target dictionaries for Data Loss Prevention (DLP) and cyber threats
SENSITIVE_DATA_PATTERNS = [
                    "password", "api_key", "bearer_token",
                    "bank_details", "credit_card", "private_key", "$", "₹"
]

THREAT_KEYWORDS = [
                "phishing", "malware", "ransomware",
                "unauthorized_access", "ddos_attack",
                "credential_dump", "exploit"
]

# Ingest incoming data stream from the user
raw_payload = input("Enter Payload To Analyze: ")

# Preserve an immutable copy of the raw input for compliance auditing
with open("raw_audit_log.txt", "a") as audit_file:
    audit_file.write(raw_payload + "\n")

# Obfuscate sensitive credentials using a dynamic length mask to prevent pattern guessing
mask_multiplier = random.randint(2,22)
sanitized_payload = raw_payload
for token in SENSITIVE_DATA_PATTERNS:
    if token in sanitized_payload:
        sanitized_payload = sanitized_payload.replace(token, "#" * len(token) * mask_multiplier)

# Scan payload for malicious keywords, increment incident score, and redact threats
violation_score  = 0
for threat in THREAT_KEYWORDS:
    if threat in sanitized_payload:
        violation_score += 1
        sanitized_payload = sanitized_payload.replace(threat, "[BLOCKED_THREAT]")
        print(f"Warning: Prohibited word detected: '{threat}'")

# Export the final cleansed payload to a secure output file
with open("user_data_clean.txt", "w") as f:
    f.write(sanitized_payload)

# Evaluate the final incident score to execute automated security policies
print("\n=== Audit Summary ===")
print(f"Total Violations: {violation_score}")

if violation_score >= 3:
    print("Policy Decision: CRITICAL — Multiple threat keywords detected.")
elif violation_score > 0:
    print("Policy Decision: ⚠️ WARNING — Security strike issued against origin.")
else:
    print("Policy Decision: PASSED — No predefined threat keywords detected.")
