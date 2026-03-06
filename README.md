# uvicorn main:app --reload --host 0.0.0.0 --port 8000
# python -m celery -A celery_app worker --loglevel=info
# python -m celery -A celery_app flower --conf=flower_config.py