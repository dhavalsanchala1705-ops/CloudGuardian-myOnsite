export interface Resource {
  id: string;
  provider: 'aws' | 'gcp';
  resourceType: string;
  resourceName: string;
  status: 'compliant' | 'non-compliant';
  createdAt: Date;
  updatedAt: Date;
}