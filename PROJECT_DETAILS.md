# Soul — Full Project Documentation

**Soul** is a full-stack **Django 5.1** crypto faucet, Get-Paid-To (GPT), advertising, and micro-task web platform. Users earn internal tokens through faucets, shortlinks, PTC ads, offerwalls, micro-tasks, daily bonuses, games, and revenue sharing, then withdraw them to cryptocurrency wallets via **FaucetPay** or **CWallet (CCPayment)**. Advertisers deposit funds via FaucetPay Merchant to run PTC campaigns and micro-tasks.

---

## 1. Tech Stack & Runtime Environment

| Layer | Details |
|---|---|
| **Framework** | Django `5.1` (Python `3.12` virtualenv in `env/`) |
| **Database** | SQLite (`db.sqlite3`) |
| **WSGI Server** | Gunicorn `23.0.0` |
| **Frontend** | Server-rendered Django templates (`templates/`) |
| **UI Libraries** | Bootstrap, jQuery, Chart.js, FontAwesome, SweetAlert, BeautyToast, AOS, Swiper, TinyMCE (`static/vendor/`) |
| **Captchas** | Google reCAPTCHA (`django-recaptcha==4.0.0`) & image captcha (`django-simple-captcha==0.6.0`) |
| **Media & Rich Text** | `pillow==10.4.0`, `django-tinymce==3.6.1`, `django-cleanup==9.0.0` |
| **Utilities** | `requests==2.31.0`, `django-extensions==3.2.3`, `django-ipware==5.0.0` |
| **Unused / Optional Deps** | `celery`, `redis`, `kombu`, `Twisted`, `autobahn`, `django-channels-presence` are listed in `requirements.txt` but not wired up in `core/settings.py` |
| **Time Config** | `TIME_ZONE = 'UTC'`, `USE_TZ = False` |

---

## 2. Directory Structure

```text
soul/
├── core/                        # Project config, URLs, emails, middleware
│   ├── middlewares/
│   │   └── vpn_proxy_middleware.py
│   ├── emails.py                # Account activation & password reset SMTP helpers
│   ├── models.py                # Abstract core_model (UUID PK)
│   ├── settings.py              # Django settings & deployment comments
│   ├── urls.py                  # Root URL routing
│   ├── asgi.py / wsgi.py
├── home/                        # Public landing, authentication, checks, context processor
│   ├── browser_check.py         # Client-Hint / header based browser blocker
│   ├── context_processors.py    # Global template context (stats, ads, notifications)
│   ├── forms.py                 # CaptchaVerify & CaptchaVerify2
│   ├── ip_check.py              # ProxyCheck.io VPN/proxy/country lookup
│   ├── models.py                # Profile, Setting, Withdrawal, Available_country, Ads_code
│   ├── urls.py
│   └── views.py
├── user_app/                    # User dashboard, earning, wallet, ads/tasks
│   ├── models.py                # History, ads, tasks, lottery, shares
│   ├── templatetags/            # shortlink_tags.py
│   ├── urls.py
│   └── views/                   # 25+ modular view files
├── manager_app/                 # Staff-only admin/manager panel & payment integrations
│   ├── ccpayment.py             # CCPayment/CWallet withdrawal API (HMAC-SHA256)
│   ├── coingecko.py             # CoinGecko live USD price updater
│   ├── faucetpay.py             # FaucetPay send payout API
│   ├── offerwall_manager.py     # Offerwall crediting helper
│   ├── hash256.py
│   ├── models.py                # Shortlink, Offerwall, Feature, Currency, Payment_request, etc.
│   ├── urls.py
│   └── views/                   # 20+ modular manager view files
├── notifications/               # Admin -> User notification senders
│   ├── models.py                # Notification, Error_notification
│   ├── urls.py
│   └── views.py
├── templates/
│   ├── home/                    # Landing, auth, error pages (403/404/500/antiadblock)
│   ├── includes/                # Alerts, toasts, anti-adblocker, maintenance banners
│   ├── manager/                 # Admin panel HTML pages
│   └── user/                    # User dashboard & feature HTML pages
├── static/                      # CSS, JS, images (currencies, flags, offerwalls, rps), vendor libs
├── media/                       # Uploaded micro-task image proofs (mt_proofs/)
├── db.sqlite3
├── manage.py
└── requirements.txt
```

---

## 3. URL Routing Overview

Root router (`core/urls.py`):

| Path Prefix | Target | Notes |
|---|---|---|
| `/` | `home.urls` | Public pages & auth |
| `/user/` | `user_app.urls` | User portal & postback/callback endpoints |
| `/manager/` | `manager_app.urls` | Staff-only manager portal (`@staff_member_required`) |
| `/manager/` | `notifications.urls` | Staff-only bulk/regional/single notification endpoints |
| `/captcha/` | `captcha.urls` | Image captcha endpoints |
| `/super_admin/` | `admin.site.urls` | Django Admin |

Custom error handlers:
- `handler404 = 'home.views.error404'`
- `handler500 = 'home.views.error500'`
- `handler403 = 'home.views.error403'`

---

## 4. Data Models Reference

### `core/models.py`
- **`core_model`** (abstract): Provides `uid = models.UUIDField(primary_key=True, editable=False, default=uuid.uuid4)`.

### `home/models.py`
- **`Profile`** (`core_model`): 1-to-1 with `django.contrib.auth.models.User`.
  - Balances & progress: `balance`, `advertiser_balance`, `energy`, `coupon`, `level`, `exp`, `offerwall_points`, `total_deposit`.
  - Payout accounts: `faucetpay_email`, `cwallet_id`.
  - Location & referrals: `ip_address`, `country`, `referral_rewards`, `referral_code`, `referred_by` (FK to `User`), `referrer_uid`.
  - Status & security: `is_email_verified`, `is_account_banned`, `email_token`, `password_reset_token`, `profile_lock_until`.
  - Cooldowns: `created_at`, `updated_at`, `last_daily_bonus_claim`, `last_faucet_claim`, `ptc_wait`, `currently_claiming_ptc`.
  - Signal: `post_save` on `User` automatically creates `Profile` and sends an activation email when `Setting("email_verification") == "on"`.
- **`Setting`**: Key-value store (`setting_name`, `setting_value`) holding dynamic configuration, rewards, limits, and API keys.
- **`Withdrawal`** (`core_model`): Completed withdrawal log (`username`, `currency_code`, `currency`, `amount`, `transiction_id`, `withdraw_time`).
- **`Available_country`**: Dynamically populated country list used for regional notifications.
- **`Ads_code`**: Named HTML/JS ad slot snippets (`code_tag`, `ads_code`).

### `user_app/models.py`
- **`Share`** (`core_model`): Revenue share ownership (`share_owner`, `share_bought_at`, `last_share_claimed`, `shares_left`).
- **`Faucet_history`** (`core_model`): Faucet claim log (`user_uid`, `user`, `faucet_claim_time`).
- **`Invalid_faucet_claim`**: Tracks failed captcha / honeypot attempts per user per day.
- **`Shortlink_hash`** (`core_model`): Temporary shortlink claim token (`user_uid`, `shortlink_uid`, `hash`, `shortlink_start_time`).
- **`Shortlink_history`** (`core_model`): Shortlink claim log with daily `claims_left`.
- **`Rps_history`** (`core_model`): Rock-Paper-Scissors game log.
- **`Offerwall_history`** (`core_model`): Offerwall claim log (`username`, `offerwall_name`, `other_details`).
- **`Ptc_ad`** (`core_model`): Advertiser PTC campaign (`user_uid`, `ad_type`, `ptc_title`, `ptc_link`, `ptc_description`, `ptc_option_name`, `token_reward`, `seconds_to_watch`, `total_views`, `total_cost`, `ptc_views_left`, `is_approved`).
- **`Ptc_history`** (`core_model`): PTC & Extra PTC claim/chargeback log (`user_uid`, `ptc_uid`, `ptc_type`, `status`).
- **`Micro_task`** (`core_model`): Advertiser micro-task (`user_uid`, `username`, `mt_title`, `mt_link`, `mt_description`, `mt_option_name`, `token_reward`, `repeat_in`, `steps`, `total_views`, `total_cost`, `views_left`, `extra_tokens_per_step`, `exp_per_step`, `total_submissions`, `rejected_submissions`, `accepted_submissions`, `image_proof`, `is_approved`).
- **`MT_submission`** (`core_model`): User proof submission (`user_uid`, `username`, `mt_uid`, `text_proof`, `image_proof`, `is_approved`, `rejected`, `submission_time`).
- **`MT_history`** (`core_model`): Micro-task claim log.
- **`Lottery_history`** (`core_model`): Past lottery winners (`winner_username`, `winning_number`, `winner_reward`, `position`, `lottery_draw_time`).
- **`Lottery_ticket`**: Active lottery tickets (`username`, `lucky_number`, `ticket_bought_time`).

### `manager_app/models.py`
- **`Shortlink`** (`core_model`): External shortlink API configs (`shortlink_name`, `shortlink_website`, `shortlink_api`, `token_reward`, `energy_reward`, `max_claim_per_day`).
- **`Offerwall`** (`core_model`): Offerwall configs (`offerwall_name`, `offerwall_description`, `is_on`, `offerwall_image_with_extension`, `offerwall_iframe_link`, `offerwall_secret_key`, `offerwall_public_key`).
- **`iFrame_option`**, **`Window_option`**, **`Micro_tasks_option`** (`core_model`): Pricing/tier options for advertisers (`option_name`, `your_commission`, duration/steps/EXP, `token_cost`, `minimum_views`).
- **`Feature`**: Feature toggles (`feature_name`, `feature_title`, `feature_description`, `feature_icon`, `is_on`) plus per-feature ad slots (`top_ads`, `bottom_ads`, `left_ads`, `right_ads`).
- **`Browser`**: Blocked browser definitions (`browser_name`, `is_blocked`).
- **`Blocked_ip`**: Blocked IP addresses (`ip_address`, `block_reason`).
- **`Available_currency`** (`core_model`): Supported payout cryptos (`is_active`, `title`, `coingecko_id`, `ccpayment_token_id`, `currency_code`, `currency`, `token_to_currency`, `currency_to_dollar`, `faucetpay`, `cwallet`).
- **`Payment_request`** (`core_model`): Pending withdrawal queue.
  - **`post_save` signal:** When `Feature("instant_withdraw").is_on` and `amount <= Setting("instant_withdraw_limit")`, automatically dispatches payout via `faucetpay_payment(...)` or `ccpayment(...)` and deletes the `Payment_request`.
- **`Deposit_history`** (`core_model`): Confirmed FaucetPay Merchant deposits.
- **`Pending_offerwall`** (`core_model`): Pending offerwall credits.
  - **`post_save` signal:** When `reward < Setting("offerwall_points_instant_payment")`, automatically credits the user via `offerwall_payment(...)` and deletes the `Pending_offerwall`.

### `notifications/models.py`
- **`Notification`** (`core_model`): User notification (`sender`, `username`, `title`, `message` as TinyMCE `HTMLField`, `is_seen`, `time`).
- **`Error_notification`** (`core_model`): Internal system error log (`subject`, `error_message`, `error_time`, `is_read`).

---

## 5. Feature Breakdown

### Authentication & Public (`home/`)
- **Landing page (`/` & `/ref-code/<referral_code>`):** Shows active features, recent withdrawals, active currencies, and ad slots. Captures referral code into `request.session['ref_profile']`.
- **Register (`/register`):** Checks blocked browsers, Google reCAPTCHA, maintenance mode (`website_status`), unique username/email/IP, username length (`<= 10`, alphanumeric), password length (`>= 8`), and ProxyCheck.io VPN/proxy detection (auto-adds VPN/proxy IPs to `Blocked_ip`). Records user country into `Available_country` and links referrer if present.
- **Login (`/login`):** Checks blocked browser, reCAPTCHA, maintenance mode, and email verification. Staff users redirect to `manager_dashboard`; standard users get a 24-hour session (`86400s`) and redirect to `dashboard`.
- **Email Activation (`/activate_email/<email_token>`):** Marks email verified, updates IP, and awards `referral_exp_reward` to the referrer.
- **Password Reset (`/password_reset`, `/password_reset/<token>`):** Sends UUID token link via Gmail SMTP and renders Django's `SetPasswordForm`.
- **Middleware (`core/middlewares/vpn_proxy_middleware.py`):** On every `POST` request, checks if the client IP is in `Blocked_ip`; if found, logs the user out and redirects to `/`.

### User Earning & Games (`user_app/`)
- **Dashboard (`/user/dashboard`):** Displays formatted (`K`/`M`/`B`) balance, advertiser balance, energy, and ad slots.
- **Manual Faucet (`/user/faucet`):** Awards `faucet_token + level_bonus` and `faucet_exp`, pays referral commission, enforces daily claim limit, honeypot field (`must_fill`), reCAPTCHA, optional image captcha (`faucet_extra_captcha`), and locks profiles after exceeding `max_invalid_faucet_claims`.
- **Shortlinks (`/user/shortlinks`, `/user/shortlink_claim_page`, `/user/shortlink_end_page/<uid>/`):** Calls external shortlink API, stores a `Shortlink_hash`, enforces `shortlink_timeout`, awards tokens, energy, EXP, and referral commission.
- **PTC Ads (Internal):** Separate **iFrame** and **Window** ad systems (`ptc_iframe`, `ptc_window`) with viewing timers and claim endpoints.
- **Extra PTC (`/user/extraptc`):** Fetches external PTC ads from **Bitcotasks** and **Offerwall.me** via bearer-authenticated GET requests. Handles postback callbacks (`bitcotasks_callback`, `exofferwallme`) with MD5 signature verification, duplicate `ptc_uid` checks, and chargeback reversal (`action == 2`).
- **Offerwalls (`/user/offerwall`):** Supports **Excentiv** (MD5), **Kiddywall** (MD5), **Timewall** (SHA-256), and **CPX Research** (MD5) postback callbacks, plus converting `offerwall_points` to tokens (`offerwall_points_to_tokens`).
- **Micro Tasks (`/user/micro_tasks`):** Users view task details and submit text/image proof for advertiser review.
- **Daily Bonus (`/user/daily_bonus`):** 24-hour cooldown coupon claim (auto-bans on early POST). Coupons convert into `energy`, `exp`, or `balance` via `/user/convert_coupons`.
- **Rock-Paper-Scissors (`/user/rps`):** Costs energy, awards tokens + level bonus + EXP + referral commission on win.
- **Lottery (`/user/lottery`, `/user/lottery_tickets`):** Displays recent winners and lets users purchase sequential `lucky_number` tickets (starting at `100000000`).
- **Revenue Share (`/user/revenue_share`, `/user/buy_shares`):** Users buy shares using `advertiser_balance` and claim daily accrued tokens over `total_share_days`.

### Wallet & Advertiser Tools (`user_app/`)
- **Deposit (`/user/deposit`, `/user/deposit_callback`):** Uses FaucetPay Merchant checkout; callback verifies token against `https://faucetpay.io/merchant/get-payment/{token}` and credits `advertiser_balance` + `total_deposit`.
- **Transfer (`/user/transfer`):** Moves tokens from main `balance` to `advertiser_balance` (locks profile on negative input).
- **Withdraw (`/user/withdraw`, `/user/withdraw_request/<key>/`):** Validates balance, minimum withdrawal, captcha, lock status, ban status, and wallet address (`faucetpay_email` or `cwallet_id`); refreshes CoinGecko prices; deducts balance; creates `Payment_request`.
- **Create/Manage PTC Ads & Micro Tasks:** Advertisers create, edit, delete campaigns and approve/reject micro-task submissions.
- **Account Utilities:** `referrals`, `history`, `profile`, `settings` (wallet updates & email verification), `notifications` (list/view/delete).

### Manager Panel (`manager_app/` & `notifications/`)
All routes are guarded by `@staff_member_required(login_url='error500')`:
- **Dashboard & Statistics:** Daily claim counts across faucet, shortlinks, offerwall, PTC, and RPS; site-wide statistics.
- **Users:** List all/banned users, search, inspect user details, ban/unban, delete, bulk ban/delete a user's referrals, manual balance deposit.
- **Moderation:** Approve/delete pending PTC ads, micro-tasks, offerwall claims, and withdrawal requests.
- **Configuration:** Website settings, details, API keys, horizontal/vertical ad codes, currencies (add/edit/delete/refresh prices), shortlinks, offerwalls, faucet/PTC/micro-task/lottery/RPS/revenue-share/daily-bonus settings.
- **Security:** Search IPs, block/unblock IPs, toggle blocked browsers.
- **Notifications:** Send TinyMCE HTML notifications to all users, users in a specific country (`Available_country`), or a single user.

---

## 6. External Integrations

| Service | File | Purpose |
|---|---|---|
| **FaucetPay Send API** | `manager_app/faucetpay.py` | Sends instant/manual crypto payouts (`https://faucetpay.io/api/v1/send`). Restores user balance on failure. |
| **FaucetPay Merchant** | `user_app/views/deposit.py` | Verifies advertiser deposits via `https://faucetpay.io/merchant/get-payment/{token}`. |
| **CCPayment (CWallet)** | `manager_app/ccpayment.py` | HMAC-SHA256 signed payouts to CWallet (`https://ccpayment.com/ccpayment/v2/applyAppWithdrawToCwallet`). |
| **CoinGecko API** | `manager_app/coingecko.py` | Fetches live USD prices (`api.coingecko.com/api/v3/simple/price`) and recalculates `token_to_currency`. |
| **ProxyCheck.io** | `home/ip_check.py` | Checks registration IPs for VPN/proxy status and country code. |
| **Google reCAPTCHA & Simple Captcha** | `home/forms.py` | Anti-bot protection on auth, faucet, and withdrawals. |
| **Gmail SMTP** | `core/emails.py` | Sends account activation and password reset emails. |
| **Bitcotasks & Offerwall.me** | `user_app/views/extraptc.py` | External PTC ad feeds and postback callbacks. |
| **Excentiv, Kiddywall, Timewall, CPX Research** | `user_app/views/offerwall.py` | Offerwall iframe embeds and postback callbacks. |

---

## 7. Global Context Processor (`home/context_processors.py`)

Runs on **every template render** and injects:
- Site metadata: `website_name`, `website_description`, `anti_adblocker`, `website_status`.
- Aggregate stats (formatted via `convert_userdata_in_MK`): `website_total_users`, `total_withdrawals`, `total_paid_amount`, `website_total_tokens_claimed`, `website_total_faucet_claimed`.
- Unread badge counts: `notifications_count` (capped at `"9+"`), `manager_notifications_count` (pending `Payment_request` count, capped at `"9+"`).
- Global ad slots: `website_top_ad`, `website_footer_ad`.

---

## 8. Deployment Notes (from `core/settings.py`)

Comments at the bottom of `core/settings.py` document a standard VPS deployment stack:
- **App path:** `/home/noor/soul`
- **Gunicorn:** systemd socket + service binding to `unix:/run/coindoog.com.gunicorn.sock` with 3 workers.
- **Nginx:** Reverse proxy to Gunicorn socket, serving `/static/` and `/media/` from `/var/www/soul`.
- **SSL:** Certbot (`certbot --nginx -d coindoog.com -d www.coindoog.com`).
- **Historical domains referenced:** `litebits.online`, `claimcrypto.cc`, `coindoog.com`.

---

## 9. Known Bugs, Security Risks & Improvement Areas

| Severity | Area | Details |
|---|---|---|
| **Critical** | `core/settings.py` | Hardcoded `SECRET_KEY`, `DEBUG = True`, `ALLOWED_HOSTS = ['*']`, Gmail credentials (`EMAIL_HOST_USER` / `EMAIL_HOST_PASSWORD`), and reCAPTCHA keys committed in source code. Move to environment variables and rotate credentials. |
| **Critical** | `user_app/views/rps.py` | Trusts `rps_result` sent by the client in `request.POST`; anything other than `"Draw"` or `"Lose"` credits a win. Game outcome must be computed server-side. |
| **High** | `user_app/views/deposit.py` | `deposit_callback` does not check whether `transaction_id` already exists in `Deposit_history`, allowing replay attacks to double-credit `advertiser_balance`. |
| **High** | Balance updates (multiple views) | All balance credits/debits use non-atomic read-modify-write patterns instead of `transaction.atomic()` + `select_for_update()` / `F()` expressions, making them vulnerable to race conditions. |
| **High** | `user_app/views/offerwall.py` | `offerwall_points_to_tokens` does not reject negative numbers (`amount_int <= 0`). |
| **High** | `user_app/views/revenue_share.py` | `buy_shares` does not reject negative `shares` (`shares <= 0`). |
| **High** | `user_app/views/daily_bonus.py` | `convert_coupons` does not reject negative `amount` (`x <= 0`). |
| **High** | `user_app/views/lottery.py` | `lottery_tickets` does not reject negative ticket counts (`x <= 0`). |
| **Medium** | `user_app/views/offerwall.py` (Timewall) | On non-`"credit"` callbacks (line 277), `amount_number` is referenced before assignment (line 281), raising `UnboundLocalError`. |
| **Medium** | `user_app/views/revenue_share.py` | Line 28 hardcodes `20` (`(share_price/100)*20`) instead of using the `share_profit` setting loaded on line 26. |
| **Medium** | `user_app/views/faucet.py` | Line 138 computes `last_claim = last_faucet_claim - time_now` (negative for past claims), so `last_claim_seconds > faucet_wait` does not enforce cooldown properly. Should be `(time_now - last_faucet_claim).total_seconds() < faucet_wait`. |
| **Medium** | `user_app/views/shortlinks.py` | `shortlink_end_page` lacks `@login_required`; `shortlink_claim_page` reads `user-uid` from `request.POST` instead of `request.user.profile.uid`. |
| **Medium** | `user_app/views/transfer.py` | Reads `user-uid` from `request.POST` instead of `request.user.profile.uid`, allowing a crafted POST to target another user's UID when updating balances. |
| **Low** | `home/context_processors.py` | Loads full querysets into Python lists (`len(list(...))`) on every request instead of using `.count()`. |
| **Low** | `manager_app/models.py` | Two signal receiver functions are both named `send_payment` (both execute via decorator registration, but the second shadows the first at module scope). |
| **Low** | `user_app/views/extraptc.py` | Sends debug notifications on every Bitcotasks/Offerwall.me callback to hardcoded username `"Soul"`. |
| **Low** | `core/emails.py` / `home/views.py` | Password reset tokens are not cleared after use, and `reset_your_password` does not handle invalid/missing tokens gracefully. |
