from cli.utils import get_remediation_engine

def remediate():
    """Trigger the remediation process for detected violations."""
    remediation_engine = get_remediation_engine()
    result = remediation_engine.remediate()
    
    if result['status'] == 'success':
        print("Remediation completed successfully.")
    else:
        print("Remediation failed:", result['message'])

if __name__ == "__main__":
    remediate()