from fastapi import APIRouter, HTTPException
from app.core.scanner.terraform_scanner import TerraformScanner
from app.core.scanner.aws_scanner import AWSSecurityScanner
from app.core.scanner.gcp_scanner import GCPSecurityScanner
from app.utils.file_ops import save_scan_results

router = APIRouter()

@router.post("/scan")
async def scan_terraform():
    try:
        terraform_scanner = TerraformScanner()
        aws_scanner = AWSSecurityScanner()
        gcp_scanner = GCPSecurityScanner()

        terraform_results = terraform_scanner.scan()
        aws_results = await aws_scanner.scan()
        gcp_results = await gcp_scanner.scan()

        combined_results = {
            "terraform": terraform_results,
            "aws": aws_results,
            "gcp": gcp_results
        }

        save_scan_results(combined_results)

        return {"status": "success", "results": combined_results}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))