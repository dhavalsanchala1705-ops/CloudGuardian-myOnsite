from typing import List, Dict
import hcl2

def parse_terraform_file(file_path: str) -> Dict:
    with open(file_path, 'r') as file:
        terraform_data = hcl2.load(file)
    return terraform_data

def extract_resources(terraform_data: Dict) -> List[Dict]:
    resources = []
    if 'resource' in terraform_data:
        for resource_type, resource_list in terraform_data['resource'].items():
            for resource_name, resource_config in resource_list.items():
                resources.append({
                    'type': resource_type,
                    'name': resource_name,
                    'config': resource_config
                })
    return resources

def parse_terraform_directory(directory_path: str) -> List[Dict]:
    import os
    terraform_files = [f for f in os.listdir(directory_path) if f.endswith('.tf')]
    all_resources = []
    for tf_file in terraform_files:
        file_path = os.path.join(directory_path, tf_file)
        terraform_data = parse_terraform_file(file_path)
        resources = extract_resources(terraform_data)
        all_resources.extend(resources)
    return all_resources