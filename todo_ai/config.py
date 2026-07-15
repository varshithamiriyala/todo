import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
BACKUP_DIR = os.path.join(BASE_DIR, "backup")
ASSETS_DIR = os.path.join(BASE_DIR, "assets")

DB_FILE = os.path.join(DATA_DIR, "todo.db")
LOG_FILE = os.path.join(DATA_DIR, "app.log")

# Ensure directories exist
for directory in [DATA_DIR, BACKUP_DIR, ASSETS_DIR]:
    if not os.path.exists(directory):
        os.makedirs(directory)

CATEGORIES = ["Work", "Personal", "Health", "Education", "Finance", "Other"]
PRIORITIES = ["Low", "Medium", "High", "Urgent"]
STATUSES = ["Pending", "In Progress", "Completed"]
