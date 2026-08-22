interface Violation {
  id: string;
  timestamp: string;
  provider: 'aws' | 'gcp';
  resourceType: string;
  resourceName: string;
  ruleName: string;
  severity: 'critical' | 'high' | 'medium' | 'low';
  action: 'detected' | 'remediated';
  status: 'pending' | 'resolved' | 'failed';
  triggeredBy: 'scheduler' | 'manual' | 'ci_pipeline' | 'attack_simulator';
  beforeState?: string;
  afterState?: string;
}