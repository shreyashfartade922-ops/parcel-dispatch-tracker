
#!/bin/bash

# Move to the project root directory
cd "$(dirname "$0")/.."

# Create backup directory
mkdir -p backups

# Create a timestamped database backup
python3 -c '
import sqlite3
from datetime import datetime

source = "data/parcels.db"
backup = "backups/parcels_backup_" + datetime.now().strftime("%Y%m%d_%H%M%S") + ".db"

with sqlite3.connect(source) as src:
    with sqlite3.connect(backup) as dst:
        src.backup(dst)

print("Database backup created:", backup)
'
