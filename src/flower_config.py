from dotenv import dotenv_values
config = dotenv_values(".env")

# Flower configuration
port = 5555
max_tasks = 10000
db = 'flower.db'  # SQLite database for persistent storage
auto_refresh = True

# Authentication (optional)
flower_password = config.get("CELERY_FLOWER_PASSWORD", "password")
basic_auth = [f'admin:{flower_password}']
