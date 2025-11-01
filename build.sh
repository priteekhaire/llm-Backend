#!/usr/bin/env bash
# exit on error
set -o errexit

pip install -r requirements.txt
python manage.py collectstatic --noinput
python manage.py migrate


# create superuser with username: admin and password: Webo@123456789
export DJANGO_SUPERUSER_USERNAME=admin
export DJANGO_SUPERUSER_EMAIL=admin@weboconnect.com
export DJANGO_SUPERUSER_PASSWORD=Webo@123456789
python create_superuser.py