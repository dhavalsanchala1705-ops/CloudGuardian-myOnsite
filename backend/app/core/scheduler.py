from apscheduler.schedulers.background import BackgroundScheduler
from .scanner.terraform_scanner import TerraformScanner
from .scanner.aws_scanner import AWSScanner
from .scanner.gcp_scanner import GCPScanner
from .alerting import Alerting
from .risk_scoring import RiskScoring
import asyncio

class Scheduler:
    def __init__(self):
        self.scheduler = BackgroundScheduler()
        self.terraform_scanner = TerraformScanner()
        self.aws_scanner = AWSScanner()
        self.gcp_scanner = GCPScanner()
        self.alerting = Alerting()
        self.risk_scoring = RiskScoring()

    def start(self):
        self.scheduler.add_job(self.run_scans_sync, 'interval', seconds=60)
        self.scheduler.start()

    def run_scans_sync(self):
        try:
            loop = asyncio.get_event_loop()
            if loop.is_running():
                asyncio.create_task(self.run_scans())
            else:
                loop.run_until_complete(self.run_scans())
        except Exception:
            asyncio.run(self.run_scans())

    async def run_scans(self):
        try:
            terraform_violations = self.terraform_scanner.scan()
            aws_violations = await self.aws_scanner.scan()
            gcp_violations = await self.gcp_scanner.scan()

            all_violations = terraform_violations + aws_violations + gcp_violations
            if all_violations:
                await self.alerting.generate_alerts(all_violations)
                self.risk_scoring.calculate_risk_score(all_violations)
        except Exception as e:
            print(f"Error in scheduler run_scans: {e}")

    def stop(self):
        if self.scheduler.running:
            self.scheduler.shutdown()