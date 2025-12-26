#! /usr/bin/env bash

# Let the DB start
sleep 10;

# Run migrations
alembic upgrade head

# Start Gunicorn
exec gunicorn -c gunicorn_conf.py app.main:app
