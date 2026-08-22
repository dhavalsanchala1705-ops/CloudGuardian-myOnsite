from datetime import datetime
import sqlite3
from typing import List, Dict, Any

class Alerting:
    def __init__(self, db_path: str = "audit_log.db"):
        self.db_path = db_path

    def log_alert(self, resource_name: str, rule_name: str, severity: str, action: str, status: str, triggered_by: str, before_state: str = "unknown", after_state: str = "unknown", provider: str = "unknown", resource_type: str = "unknown"):
        timestamp = datetime.utcnow().isoformat()
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                cursor.execute('''
                    CREATE TABLE IF NOT EXISTS audit_logs (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        timestamp TEXT,
                        provider TEXT,
                        resource_type TEXT,
                        resource_name TEXT,
                        rule_name TEXT,
                        severity TEXT,
                        action TEXT,
                        status TEXT,
                        triggered_by TEXT,
                        before_state TEXT,
                        after_state TEXT
                    )
                ''')
                cursor.execute('''
                    INSERT INTO audit_logs (timestamp, provider, resource_type, resource_name, rule_name,
                                       severity, action, status, triggered_by, before_state, after_state)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                ''', (timestamp, provider, resource_type, resource_name, rule_name,
                      severity, action, status, triggered_by, before_state, after_state))
                conn.commit()
        except Exception as e:
            print(f"Error logging alert to SQLite: {e}")

    def generate_alert(self, resource_name: str, rule_name: str, severity: str, triggered_by: str = "system"):
        action = "alert"
        status = "generated"
        before_state = "unknown"
        after_state = "unknown"
        self.log_alert(resource_name, rule_name, severity, action, status, triggered_by, before_state, after_state)

    async def generate_alerts(self, violations: List[Dict[str, Any]]):
        for violation in violations:
            resource_name = violation.get("resource_name") or violation.get("resource_id", "unknown")
            rule_name = violation.get("rule_name") or violation.get("rule_id", "Security Violation")
            severity = violation.get("severity", "medium")
            provider = violation.get("provider", "aws")
            resource_type = violation.get("resource_type", "resource")
            self.log_alert(resource_name, rule_name, severity, "alert", "generated", "scheduler", provider=provider, resource_type=resource_type)