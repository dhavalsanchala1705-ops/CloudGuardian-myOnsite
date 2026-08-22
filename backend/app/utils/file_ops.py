import json
import os
import shutil
from typing import Any, Dict

def read_file(file_path: str) -> str:
    with open(file_path, 'r') as file:
        return file.read()

def write_file(file_path: str, content: str):
    with open(file_path, 'w') as file:
        file.write(content)

def backup_file(file_path: str) -> str:
    backup_path = f"{file_path}.bak"
    if os.path.exists(file_path):
        shutil.copyfile(file_path, backup_path)
    return backup_path

def backup_terraform_file(resource_name: str = "main.tf") -> str:
    backup_dir = "backups"
    os.makedirs(backup_dir, exist_ok=True)
    target_path = resource_name if os.path.exists(resource_name) else "main.tf"
    backup_path = os.path.join(backup_dir, f"{os.path.basename(target_path)}.bak")
    if os.path.exists(target_path):
        shutil.copyfile(target_path, backup_path)
    return backup_path

def save_scan_results(results: Dict[str, Any], output_path: str = "data/scan_results.json"):
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, 'w') as f:
        json.dump(results, f, indent=2, default=str)

def delete_file(file_path: str):
    if os.path.exists(file_path):
        os.remove(file_path)

def file_exists(file_path: str) -> bool:
    return os.path.isfile(file_path)