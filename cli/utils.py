def print_help():
    help_text = """
    CloudGuardian Sentinel CLI Utility Functions

    Available Commands:
    - scan: Scan Terraform files for violations.
    - remediate: Trigger remediation actions for detected violations.
    - rollback: Rollback the last remediation action.
    - audit: Retrieve audit logs of actions taken.
    - resources: Retrieve the inventory of cloud resources.
    - simulate: Simulate an attack to test the system.

    Usage:
    python cli.py <command> [options]
    """
    print(help_text)