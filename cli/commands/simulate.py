import click
from cli.utils import simulate_attack

@click.command()
@click.argument('attack_type', type=click.Choice(['public_db', 'open_ssh', 'unencrypted_storage'], case_sensitive=False))
def simulate(attack_type):
    """Simulate an attack by injecting a vulnerability into the Terraform configuration."""
    result = simulate_attack(attack_type)
    if result:
        click.echo(f"Successfully simulated {attack_type} vulnerability.")
    else:
        click.echo(f"Failed to simulate {attack_type} vulnerability.")

if __name__ == "__main__":
    simulate()