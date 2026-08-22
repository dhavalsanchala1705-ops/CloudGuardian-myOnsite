from typing import List
import sqlite3
import click

DATABASE = 'path/to/audit.db'  # Update with the actual path to your SQLite database

def fetch_audit_logs() -> List[dict]:
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM audit")
    rows = cursor.fetchall()
    conn.close()

    audit_logs = []
    for row in rows:
        audit_logs.append({
            "id": row[0],
            "timestamp": row[1],
            "provider": row[2],
            "resource_type": row[3],
            "resource_name": row[4],
            "rule_name": row[5],
            "severity": row[6],
            "action": row[7],
            "status": row[8],
            "triggered_by": row[9],
            "before_state": row[10],
            "after_state": row[11],
        })
    return audit_logs

@click.command()
def audit():
    """Retrieve and display audit logs."""
    logs = fetch_audit_logs()
    for log in logs:
        click.echo(f"{log['timestamp']} - {log['action']} on {log['resource_name']} (Status: {log['status']})")

if __name__ == "__main__":
    audit()