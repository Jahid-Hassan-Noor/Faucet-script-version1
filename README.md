# Soul

Soul is a Django-based cryptocurrency faucet and Get-Paid-To (GPT) platform. Users can earn tokens through faucets, shortlinks, paid-to-click ads, offerwalls, micro-tasks, bonuses, and games, then request cryptocurrency withdrawals. The platform also includes advertiser tools and a staff management panel.

## Features

- User registration, email verification, profiles, and referrals
- Faucet claims, shortlinks, PTC ads, offerwalls, and micro-tasks
- Advertiser deposits, campaign management, and withdrawals
- Staff tools for users, payments, settings, and notifications
- FaucetPay and CCPayment integrations

## Tech stack

- Python 3.12
- Django 5.1
- SQLite
- Server-rendered Django templates

## Local setup

```bash
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Configure these environment variables for email, reCAPTCHA, and a deployment secret key:

```text
DJANGO_SECRET_KEY
EMAIL_HOST_USER
EMAIL_HOST_PASSWORD
RECAPTCHA_PUBLIC_KEY
RECAPTCHA_PRIVATE_KEY
```

## Documentation

See [PROJECT_DETAILS.md](PROJECT_DETAILS.md) for the project structure, feature and model details, integrations, deployment notes, and known issues.
