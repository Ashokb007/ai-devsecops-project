import json

def analyze(vulnerability):
    if "HIGH" in vulnerability:
        return "BLOCK_DEPLOYMENT"
    else:
        return "ALLOW"

# example
print(analyze("HIGH SQL Injection"))