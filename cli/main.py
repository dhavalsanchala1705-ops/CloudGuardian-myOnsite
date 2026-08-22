import click
from cli.commands.scan import scan_command
from cli.commands.remediate import remediate_command
from cli.commands.rollback import rollback_command
from cli.commands.audit import audit_command
from cli.commands.resources import resources_command
from cli.commands.simulate import simulate_command

@click.group()
def cli():
    """CloudGuardian Sentinel CLI"""
    pass

cli.add_command(scan_command)
cli.add_command(remediate_command)
cli.add_command(rollback_command)
cli.add_command(audit_command)
cli.add_command(resources_command)
cli.add_command(simulate_command)

if __name__ == "__main__":
    cli()