#!/bin/sh

sleep 5

alembic upgrade head

python run.py