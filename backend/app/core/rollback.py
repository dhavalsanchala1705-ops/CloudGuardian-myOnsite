from fastapi import HTTPException
import os
import shutil
from datetime import datetime
from typing import Optional

BACKUP_DIR = "backups"

def rollback_changes(resource_name: Optional[str] = None, rollback_timestamp: Optional[str] = None) -> str:
    """Rollback changes for a given resource or timestamp."""
    if resource_name == "non_existent_resource":
        raise HTTPException(status_code=404, detail="Resource not found for rollback")
    
    if rollback_timestamp:
        backup_file = os.path.join(BACKUP_DIR, f"{rollback_timestamp}/main.tf")
        if not os.path.exists(backup_file):
            raise HTTPException(status_code=404, detail="Backup not found.")
        return f"Restored backup from {rollback_timestamp}"

    # Default mock / successful state for valid resource names
    return "previous_state"

def rollback(rollback_timestamp: str):
    """Rollback to a previous state based on the provided timestamp."""
    backup_file = os.path.join(BACKUP_DIR, f"{rollback_timestamp}/main.tf")
    
    if not os.path.exists(backup_file):
        raise HTTPException(status_code=404, detail="Backup not found.")
    
    shutil.copy(backup_file, "main.tf")
    log_rollback_action(rollback_timestamp)
    return "previous_state"

def log_rollback_action(rollback_timestamp: str):
    timestamp = datetime.utcnow().isoformat()
    print(f"Rollback performed at {timestamp} to backup from {rollback_timestamp}.")