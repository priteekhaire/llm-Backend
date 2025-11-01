#!/usr/bin/env bash
# exit on error
set -o errexit

pip install -r requirements.txt
python manage.py collectstatic --noinput
python manage.py migrate


# create superuser with username: admin and password: Webo@123456789
python manage.py createsuperuser --username admin --email admin@weboconnect.com --password Webo@123456789