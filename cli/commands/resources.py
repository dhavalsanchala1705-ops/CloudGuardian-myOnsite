from cli.utils import get_resource_inventory

def resources_command():
    """Command to retrieve resource inventory."""
    resources = get_resource_inventory()
    print(resources)

if __name__ == "__main__":
    resources_command()