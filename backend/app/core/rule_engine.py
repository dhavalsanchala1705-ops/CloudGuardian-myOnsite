from typing import List, Dict, Any, Optional
import yaml
import os

DEFAULT_RULES_PATH = os.path.join(os.path.dirname(__file__), "..", "..", "rules", "security_rules.yaml")

class RuleEngine:
    def __init__(self, rules_file: Optional[str] = None):
        self.rules = []
        if rules_file:
            self.load_rules(rules_file)
        else:
            self.load_rules(DEFAULT_RULES_PATH)

    def load_rules(self, rules_file: str) -> List[Dict[str, Any]]:
        target_path = rules_file
        if not os.path.exists(target_path):
            target_path = DEFAULT_RULES_PATH

        if os.path.exists(target_path):
            try:
                with open(target_path, 'r') as file:
                    data = yaml.safe_load(file)
                    self.rules = data.get('rules', []) if isinstance(data, dict) else []
            except Exception as e:
                print(f"Error loading rules from {target_path}: {e}")
                self.rules = self._get_fallback_rules()
        else:
            self.rules = self._get_fallback_rules()

        return self.rules

    def _get_fallback_rules(self) -> List[Dict[str, Any]]:
        return [
            {
                'id': 'SG001',
                'name': 'Open SSH Access',
                'provider': 'aws',
                'resource_type': 'security_group',
                'severity': 'high',
                'condition': {'port': 22, 'cidr': '0.0.0.0/0'}
            },
            {
                'id': 'DB001',
                'name': 'Public Database Exposure',
                'provider': 'aws',
                'resource_type': 'security_group',
                'severity': 'critical',
                'condition': {'port': 5432, 'cidr': '0.0.0.0/0'}
            },
            {
                'id': 'S3001',
                'name': 'Unencrypted Storage',
                'provider': 'aws',
                'resource_type': 's3',
                'severity': 'medium',
                'condition': {'encryption': False}
            }
        ]

    def evaluate(self, resource: Dict[str, Any]) -> List[Dict[str, Any]]:
        violations = []
        res_props = resource.get('properties', resource)
        for rule in self.rules:
            if self.match_condition(rule.get('condition', {}), res_props):
                violations.append({
                    'id': rule['id'],
                    'rule_id': rule['id'],
                    'resource': resource,
                    'severity': rule['severity'],
                    'name': rule['name'],
                    'rule_name': rule['name']
                })
        return violations

    def detect(self, resource: Dict[str, Any]) -> List[Dict[str, Any]]:
        return self.evaluate(resource)

    def match_condition(self, condition: Dict[str, Any], resource: Dict[str, Any]) -> bool:
        for key, value in condition.items():
            if key == 'port' and resource.get('port') != value:
                return False
            if key == 'cidr' and resource.get('cidr') != value:
                return False
            if key == 'encryption' and resource.get('encryption') != value:
                return False
        return True

    def remediate(self, resource: Dict[str, Any]) -> Dict[str, Any]:
        remediated = dict(resource)
        if 'properties' in remediated:
            props = dict(remediated['properties'])
            if props.get('cidr') == '0.0.0.0/0':
                props['cidr'] = '10.0.0.0/16'
            if props.get('encryption') is False:
                props['encryption'] = True
            remediated['properties'] = props
        return remediated
