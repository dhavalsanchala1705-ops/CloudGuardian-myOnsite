from typing import List, Dict, Any
import asyncio
import logging

logger = logging.getLogger(__name__)

class GCPScanner:
    def __init__(self):
        self.project_id = "your-gcp-project-id"

    async def scan_firewall_rules(self) -> List[Dict[str, Any]]:
        violations = []
        try:
            from google.cloud import compute_v1
            firewall_client = compute_v1.FirewallsClient()
            firewalls = firewall_client.list(project=self.project_id)

            for firewall in firewalls:
                if self.is_open_to_world(firewall):
                    violations.append({
                        "provider": "gcp",
                        "resource_type": "firewall_rule",
                        "resource_name": firewall.name,
                        "severity": "high",
                        "description": "Firewall rule allows open access to the world."
                    })
        except Exception as e:
            logger.warning(f"GCP scan_firewall_rules skipped/failed: {e}")
        return violations

    async def scan_cloud_sql_instances(self) -> List[Dict[str, Any]]:
        violations = []
        try:
            from google.cloud import compute_v1
            sql_admin_client = compute_v1.SqlInstancesClient()
            instances = sql_admin_client.list(project=self.project_id)

            for instance in instances:
                if self.is_publicly_accessible(instance):
                    violations.append({
                        "provider": "gcp",
                        "resource_type": "cloud_sql_instance",
                        "resource_name": instance.name,
                        "severity": "critical",
                        "description": "Cloud SQL instance is publicly accessible."
                    })
        except Exception as e:
            logger.warning(f"GCP scan_cloud_sql_instances skipped/failed: {e}")
        return violations

    def is_open_to_world(self, firewall):
        for rule in getattr(firewall, 'allowed', []):
            if getattr(rule, 'IPProtocol', '') == "tcp" and any(
                str(port) == "0" for port in getattr(rule, 'ports', [])
            ):
                return True
        return False

    def is_publicly_accessible(self, instance):
        settings = getattr(instance, 'settings', None)
        ip_config = getattr(settings, 'ip_configuration', None) if settings else None
        return getattr(ip_config, 'require_ssl', True) is False

    async def scan(self) -> List[Dict[str, Any]]:
        firewall_violations = await self.scan_firewall_rules()
        sql_violations = await self.scan_cloud_sql_instances()
        return firewall_violations + sql_violations

# Alias for compatibility
GCPSecurityScanner = GCPScanner