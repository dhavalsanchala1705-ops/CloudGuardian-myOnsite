import click
from backend.app.core.scanner.terraform_scanner import TerraformScanner
from backend.app.core.scanner.aws_scanner import AWSSecurityScanner
from backend.app.core.scanner.gcp_scanner import GCPSecurityScanner

@click.command()
@click.option('--path', default='.', help='Path to the Terraform files to scan.')
def scan(path):
    """Scan Terraform files for security violations."""
    click.echo(f'Scanning Terraform files in {path}...')

    # Initialize scanners
    terraform_scanner = TerraformScanner()
    aws_scanner = AWSSecurityScanner()
    gcp_scanner = GCPSecurityScanner()

    # Perform scans
    terraform_violations = terraform_scanner.scan(path)
    aws_violations = aws_scanner.scan()
    gcp_violations = gcp_scanner.scan()

    # Combine violations
    all_violations = terraform_violations + aws_violations + gcp_violations

    if all_violations:
        click.echo(f'Found {len(all_violations)} violations:')
        for violation in all_violations:
            click.echo(f'- {violation}')
    else:
        click.echo('No violations found.')

if __name__ == '__main__':
    scan()