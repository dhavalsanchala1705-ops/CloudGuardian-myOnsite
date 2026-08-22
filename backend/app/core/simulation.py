from typing import Dict, Any

async def simulate_attack(attack_type: str) -> Dict[str, Any]:
    attack_type_clean = attack_type.lower().replace(" ", "_")
    
    simulations = {
        "public_db": {
            "attack": "Public Database Exposure Simulation",
            "vulnerability": "Security Group port 5432 exposed to 0.0.0.0/0",
            "severity": "critical",
            "impact": "Database port accessible globally, simulated data exfiltration vector.",
            "status": "simulated"
        },
        "public_database_vulnerability": {
            "attack": "Public Database Exposure Simulation",
            "vulnerability": "Security Group port 5432 exposed to 0.0.0.0/0",
            "severity": "critical",
            "impact": "Database port accessible globally, simulated data exfiltration vector.",
            "status": "simulated"
        },
        "open_ssh": {
            "attack": "Open SSH Access Simulation",
            "vulnerability": "Security Group port 22 open to 0.0.0.0/0",
            "severity": "high",
            "impact": "SSH port open to worldwide brute-force attempts.",
            "status": "simulated"
        },
        "open_ssh_vulnerability": {
            "attack": "Open SSH Access Simulation",
            "vulnerability": "Security Group port 22 open to 0.0.0.0/0",
            "severity": "high",
            "impact": "SSH port open to worldwide brute-force attempts.",
            "status": "simulated"
        },
        "unencrypted_storage": {
            "attack": "Unencrypted Bucket Simulation",
            "vulnerability": "S3/CloudStorage bucket lacking default server-side encryption",
            "severity": "medium",
            "impact": "Data stored in plaintext without KMS key enforcement.",
            "status": "simulated"
        }
    }
    
    return simulations.get(attack_type_clean, {
        "attack": f"Custom Attack Simulation ({attack_type})",
        "vulnerability": "Simulated configuration weakness",
        "severity": "medium",
        "impact": "Potential security exposure detected during simulation.",
        "status": "simulated"
    })
