from typing import List, Dict, Any
import asyncio
import logging

logger = logging.getLogger(__name__)

class AWSSecurityScanner:
    def __init__(self):
        self.ec2_client = None
        self.rds_client = None
        self.s3_client = None
        try:
            import boto3
            self.ec2_client = boto3.client('ec2')
            self.rds_client = boto3.client('rds')
            self.s3_client = boto3.client('s3')
        except Exception as e:
            logger.warning(f"AWS Boto3 initialization failed: {e}")

    async def scan_security_groups(self) -> List[Dict[str, Any]]:
        violations = []
        if not self.ec2_client:
            return violations
        try:
            response = self.ec2_client.describe_security_groups()
            for sg in response.get('SecurityGroups', []):
                for permission in sg.get('IpPermissions', []):
                    if permission.get('FromPort') == 22 and permission.get('IpRanges') == [{'CidrIp': '0.0.0.0/0'}]:
                        violations.append({
                            'provider': 'aws',
                            'resource_type': 'security_group',
                            'resource_id': sg['GroupId'],
                            'resource_name': sg['GroupId'],
                            'violation': 'Open SSH Access',
                            'rule_name': 'Open SSH Access',
                            'severity': 'high'
                        })
                    if permission.get('FromPort') == 5432 and permission.get('IpRanges') == [{'CidrIp': '0.0.0.0/0'}]:
                        violations.append({
                            'provider': 'aws',
                            'resource_type': 'security_group',
                            'resource_id': sg['GroupId'],
                            'resource_name': sg['GroupId'],
                            'violation': 'Public Database Exposure',
                            'rule_name': 'Public Database Exposure',
                            'severity': 'critical'
                        })
        except Exception as e:
            logger.warning(f"AWS scan_security_groups failed: {e}")
        return violations

    async def scan_rds_instances(self) -> List[Dict[str, Any]]:
        violations = []
        if not self.rds_client:
            return violations
        try:
            response = self.rds_client.describe_db_instances()
            for db in response.get('DBInstances', []):
                if db.get('PubliclyAccessible'):
                    violations.append({
                        'provider': 'aws',
                        'resource_type': 'rds',
                        'resource_id': db['DBInstanceIdentifier'],
                        'resource_name': db['DBInstanceIdentifier'],
                        'violation': 'Public Database Exposure',
                        'rule_name': 'Public Database Exposure',
                        'severity': 'critical'
                    })
        except Exception as e:
            logger.warning(f"AWS scan_rds_instances failed: {e}")
        return violations

    async def scan_s3_buckets(self) -> List[Dict[str, Any]]:
        violations = []
        if not self.s3_client:
            return violations
        try:
            response = self.s3_client.list_buckets()
            for bucket in response.get('Buckets', []):
                bucket_name = bucket['Name']
                try:
                    bucket_acl = self.s3_client.get_bucket_acl(Bucket=bucket_name)
                    if any(grant.get('Grantee', {}).get('URI') == 'http://acs.amazonaws.com/groups/global/AllUsers' for grant in bucket_acl.get('Grants', [])):
                        violations.append({
                            'provider': 'aws',
                            'resource_type': 's3',
                            'resource_id': bucket_name,
                            'resource_name': bucket_name,
                            'violation': 'Unencrypted Storage',
                            'rule_name': 'Unencrypted Storage',
                            'severity': 'medium'
                        })
                except Exception as b_e:
                    logger.warning(f"Failed checking bucket ACL for {bucket_name}: {b_e}")
        except Exception as e:
            logger.warning(f"AWS scan_s3_buckets failed: {e}")
        return violations

    async def scan(self) -> List[Dict[str, Any]]:
        tasks = [
            self.scan_security_groups(),
            self.scan_rds_instances(),
            self.scan_s3_buckets()
        ]
        results = await asyncio.gather(*tasks)
        violations = [violation for sublist in results for violation in sublist]
        return violations

# Alias for compatibility
AWSScanner = AWSSecurityScanner
