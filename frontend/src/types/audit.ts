export interface AuditLog {
  id: number;
  timestamp: string;
  provider: string;
  resource_type: string;
  resource_name: string;
  rule_name: string;
  severity: string;
  action: string;
  status: string;
  triggered_by: 'scheduler' | 'manual' | 'ci_pipeline' | 'attack_simulator';
  before_state: string;
  after_state: string;
}