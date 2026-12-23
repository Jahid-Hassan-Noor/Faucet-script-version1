from datetime import date, datetime, timedelta
from hashlib import sha256
from unittest.mock import Mock, patch

from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from home.models import Ads_code, Profile, Setting
from notifications.models import Notification
from manager_app.models import (
    Deposit_history,
    Deposit_transaction,
    Feature,
    Offerwall,
    Pending_offerwall,
    Shortlink,
)
from user_app.models import Lottery_ticket, Share, Shortlink_hash


class HighImpactBalanceFlowTests(TestCase):
    def setUp(self):
        Setting.objects.create(setting_name="email_verification", setting_value="off")
        self.user = User.objects.create_user(username="testuser", password="test-password")
        self.profile = Profile.objects.get(user=self.user)
        self.client.force_login(self.user)

    def set_setting(self, name, value):
        Setting.objects.create(setting_name=name, setting_value=str(value))

    def configure_template_context(self):
        for name, value in {
            "website_name": "Test site",
            "website_description": "Test description",
            "anti_adblocker": "off",
            "website_status": "on",
            "website_total_tokens_claimed": "0",
            "total_paid": "0",
        }.items():
            self.set_setting(name, value)
        for code_tag in ("website_top", "website_footer"):
            Ads_code.objects.get_or_create(code_tag=code_tag, defaults={"ads_code": ""})

    def test_deposit_callback_credits_transaction_only_once(self):
        self.profile.advertiser_balance = 10
        self.profile.save(update_fields=["advertiser_balance"])
        self.set_setting("faucetpay_merchant_username", "test-merchant")
        self.set_setting("token_to_dollar", "0.5")
        response = Mock()
        response.json.return_value = {
            "valid": True,
            "merchant_username": "test-merchant",
            "custom": str(self.profile.uid),
            "amount1": "3",
            "currency1": "USD",
            "transaction_id": "test-transaction",
        }

        with patch("user_app.views.deposit.requests.get", return_value=response):
            self.client.post(reverse("deposit_callback"), {"token": "provider-token"})
            self.client.post(reverse("deposit_callback"), {"token": "provider-token"})

        self.profile.refresh_from_db()
        self.assertEqual(Deposit_history.objects.filter(transaction_id="test-transaction").count(), 1)
        self.assertEqual(Deposit_transaction.objects.filter(transaction_id="test-transaction").count(), 1)
        self.assertEqual(self.profile.advertiser_balance, 16)
        self.assertEqual(self.profile.total_deposit, 3)

    def test_offerwall_conversion_rejects_nonpositive_or_fractional_points(self):
        self.profile.offerwall_points = 10
        self.profile.balance = 5
        self.profile.save(update_fields=["offerwall_points", "balance"])
        self.set_setting("offerwall_points_to_tokens", "2.5")
        total_tokens = Setting.objects.create(
            setting_name="website_total_tokens_claimed",
            setting_value="0",
        )

        for amount in ("-1", "0", "1.5", "nan", "1e100"):
            self.client.post(reverse("offerwall_points_to_tokens"), {
                "offerwall_points_amount": amount,
            })

        self.profile.refresh_from_db()
        self.assertEqual(self.profile.offerwall_points, 10)
        self.assertEqual(self.profile.balance, 5)

        self.client.post(reverse("offerwall_points_to_tokens"), {
            "offerwall_points_amount": "2",
        })
        self.profile.refresh_from_db()
        total_tokens.refresh_from_db()
        self.assertEqual(self.profile.offerwall_points, 8)
        self.assertEqual(self.profile.balance, 10)
        self.assertEqual(float(total_tokens.setting_value), 5)

    def test_share_purchase_rejects_nonpositive_counts_and_debits_atomically(self):
        self.profile.advertiser_balance = 20
        self.profile.save(update_fields=["advertiser_balance"])
        self.set_setting("share_price", "5")
        self.set_setting("total_share_days", "10")

        for shares in ("-1", "0", "not-a-number", "1000000000000000000000000000000"):
            self.client.post(reverse("buy_shares"), {"shares": shares})

        self.profile.refresh_from_db()
        self.assertEqual(self.profile.advertiser_balance, 20)
        self.assertEqual(Share.objects.filter(share_owner=self.user.username).count(), 0)

        self.client.post(reverse("buy_shares"), {"shares": "2"})
        self.profile.refresh_from_db()
        self.assertEqual(self.profile.advertiser_balance, 10)
        self.assertEqual(Share.objects.filter(share_owner=self.user.username).count(), 2)

    def test_coupon_conversion_rejects_nonpositive_amounts_and_spends_current_balance(self):
        self.profile.coupon = 10
        self.profile.energy = None
        self.profile.balance = 2
        self.profile.save(update_fields=["coupon", "energy", "balance"])
        self.set_setting("coupon_to_energy", "3")
        self.set_setting("coupon_to_token", "2")
        self.set_setting("exp_to_coupon", "2")

        for amount in ("-1", "0", "not-a-number", "1000000000000000000000000000000"):
            self.client.post(reverse("convert_coupons"), {
                "reward": "token",
                "amount": amount,
            })

        self.profile.refresh_from_db()
        self.assertEqual(self.profile.coupon, 10)
        self.assertEqual(self.profile.balance, 2)

        self.client.post(reverse("convert_coupons"), {
            "reward": "energy",
            "amount": "2",
        })
        self.client.post(reverse("convert_coupons"), {
            "reward": "token",
            "amount": "2",
        })
        self.profile.refresh_from_db()
        self.assertEqual(self.profile.coupon, 6)
        self.assertEqual(self.profile.energy, 6)
        self.assertEqual(self.profile.balance, 6)

    def test_repeated_revenue_share_claim_does_not_credit_twice(self):
        Feature.objects.create(feature_name="revenue_share")
        self.set_setting("share_price", "10")
        self.set_setting("total_share_days", "10")
        self.set_setting("share_profit", "20")
        share = Share.objects.create(
            share_owner=self.user.username,
            shares_left=10,
            last_share_claimed=date.today() - timedelta(days=1),
        )

        self.client.post(reverse("revenue_share"))
        self.client.post(reverse("revenue_share"))

        self.profile.refresh_from_db()
        share.refresh_from_db()
        self.assertEqual(self.profile.balance, 1)
        self.assertEqual(share.shares_left, 9)

    def test_lottery_purchase_rejects_nonpositive_counts_and_debits_atomically(self):
        Feature.objects.create(feature_name="lottery")
        self.profile.balance = 20
        self.profile.save(update_fields=["balance"])
        self.set_setting("lottery_status", "on")
        self.set_setting("lottery_ticket_price", "5")

        for tickets in ("-1", "0", "not-a-number", "1000000000000000000000000000000"):
            self.client.post(reverse("lottery_tickets"), {"tickets": tickets})

        self.profile.refresh_from_db()
        self.assertEqual(self.profile.balance, 20)
        self.assertEqual(Lottery_ticket.objects.count(), 0)

        self.client.post(reverse("lottery_tickets"), {"tickets": "2"})
        self.profile.refresh_from_db()
        tickets = Lottery_ticket.objects.order_by("lucky_number")
        self.assertEqual(self.profile.balance, 10)
        self.assertEqual(tickets.count(), 2)
        self.assertEqual(list(tickets.values_list("lucky_number", flat=True)), [100000000, 100000001])

    def test_timewall_chargeback_records_negative_reward(self):
        secret = "timewall-test-secret"
        Offerwall.objects.create(offerwall_name="timewall", offerwall_secret_key=secret)
        self.set_setting("offerwall_points_instant_payment", "0.1")
        signature = sha256(
            f"{self.user.username}1.0{secret}".encode(),
        ).hexdigest()

        with patch("manager_app.models.offerwall_payment") as offerwall_payment:
            response = self.client.get(reverse("offerwall_timewall"), {
                "userid": self.user.username,
                "type": "chargeback",
                "transactionid": "timewall-transaction",
                "reward": "5",
                "revenue": "1.0",
                "hash": signature,
                "userip": "127.0.0.1",
            })

        self.assertEqual(response.status_code, 200)
        offerwall_payment.assert_called_once()
        self.assertEqual(offerwall_payment.call_args.args[1], -5)
        self.assertFalse(Pending_offerwall.objects.exists())

    def test_revenue_share_uses_configured_profit_percentage(self):
        self.configure_template_context()
        Feature.objects.create(feature_name="revenue_share")
        self.set_setting("share_price", "100")
        self.set_setting("total_share_days", "10")
        self.set_setting("share_profit", "50")

        response = self.client.get(reverse("revenue_share"))

        self.assertEqual(response.context["tokens_per_day"], 15)

    def configure_faucet(self, last_claim):
        Feature.objects.create(feature_name="faucet")
        self.profile.last_faucet_claim = last_claim
        self.profile.profile_lock_until = datetime.now() - timedelta(hours=1)
        self.profile.save(update_fields=["last_faucet_claim", "profile_lock_until"])
        for name, value in {
            "faucet_wait": "60",
            "faucet_token": "5",
            "faucet_exp": "1",
            "referral_commission": "5",
            "website_total_tokens_claimed": "0",
            "max_faucet_claims_per_day": "3",
            "max_invalid_faucet_claims": "5",
            "faucet_extra_captcha": "off",
            "lock_profile_faucet": "1",
        }.items():
            self.set_setting(name, value)

    def test_faucet_cooldown_bans_claims_before_wait_elapsed(self):
        self.configure_faucet(datetime.now() - timedelta(seconds=10))

        with patch("user_app.views.faucet.CaptchaVerify.is_valid", return_value=True):
            self.client.post(reverse("faucet"))

        self.profile.refresh_from_db()
        self.assertTrue(self.profile.is_account_banned)
        self.assertEqual(self.profile.balance, 0)

    def test_faucet_cooldown_allows_claim_after_wait_elapsed(self):
        self.configure_faucet(datetime.now() - timedelta(seconds=120))

        with patch("user_app.views.faucet.CaptchaVerify.is_valid", return_value=True):
            self.client.post(reverse("faucet"))

        self.profile.refresh_from_db()
        self.assertFalse(self.profile.is_account_banned)
        self.assertEqual(self.profile.balance, 5)

    def test_shortlink_claim_uses_authenticated_profile_uid(self):
        self.configure_template_context()
        other_user = User.objects.create_user(username="otheruser", password="test-password")
        shortlink = Shortlink.objects.create(shortlink_name="test-shortlink")
        api_response = Mock()
        api_response.json.return_value = {
            "status": "success",
            "shortenedUrl": "https://short.example/test",
        }

        with patch("user_app.views.shortlinks.requests.get", return_value=api_response):
            response = self.client.post(reverse("shortlink_claim_page"), {
                "user-uid": str(other_user.profile.uid),
                "shortlink-uid": str(shortlink.uid),
            })

        self.assertEqual(response.status_code, 200)
        shortlink_hash = Shortlink_hash.objects.get(shortlink_uid=str(shortlink.uid))
        self.assertEqual(shortlink_hash.user_uid, str(self.profile.uid))

    def test_shortlink_end_page_requires_login_and_hash_ownership(self):
        other_user = User.objects.create_user(username="otheruser", password="test-password")
        shortlink = Shortlink.objects.create(shortlink_name="test-shortlink")
        shortlink_hash = Shortlink_hash.objects.create(
            user_uid=str(other_user.profile.uid),
            shortlink_uid=str(shortlink.uid),
            hash="other-users-shortlink-hash",
        )
        url = reverse("shortlink_end_page", args=[shortlink_hash.hash])

        self.client.logout()
        anonymous_response = self.client.get(url)
        self.assertEqual(anonymous_response.status_code, 302)

        self.client.force_login(self.user)
        other_user_response = self.client.get(url)
        self.assertEqual(other_user_response.status_code, 302)
        self.assertEqual(other_user_response.url, reverse("shortlinks"))

    def test_transfer_ignores_submitted_user_uid(self):
        other_user = User.objects.create_user(username="otheruser", password="test-password")
        other_profile = Profile.objects.get(user=other_user)
        self.profile.balance = 100
        self.profile.advertiser_balance = 5
        self.profile.save(update_fields=["balance", "advertiser_balance"])
        other_profile.balance = 50
        other_profile.save(update_fields=["balance"])
        Ads_code.objects.create(code_tag="deposit_left", ads_code="")
        Ads_code.objects.create(code_tag="deposit_right", ads_code="")

        response = self.client.post(reverse("transfer"), {
            "user-uid": str(other_profile.uid),
            "transfer-token-amount": "10",
        })

        self.assertEqual(response.status_code, 302)
        self.profile.refresh_from_db()
        other_profile.refresh_from_db()
        self.assertEqual(self.profile.balance, 90)
        self.assertEqual(self.profile.advertiser_balance, 15)
        self.assertEqual(other_profile.balance, 50)

    def test_password_reset_token_is_consumed_after_successful_reset(self):
        reset_token = "one-time-reset-token"
        self.profile.password_reset_token = reset_token
        self.profile.save(update_fields=["password_reset_token"])
        new_password = "Z7!nQ4@tS9#pW2"

        response = self.client.post(
            reverse("reset_your_password", args=[reset_token]),
            {"new_password1": new_password, "new_password2": new_password},
        )

        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.url, "/")
        self.profile.refresh_from_db()
        self.user.refresh_from_db()
        self.assertIsNone(self.profile.password_reset_token)
        self.assertTrue(self.user.check_password(new_password))

        replay_response = self.client.get(reverse("reset_your_password", args=[reset_token]))
        self.assertRedirects(
            replay_response,
            reverse("password_reset"),
            fetch_redirect_response=False,
        )

    def test_password_reset_handles_invalid_tokens_and_preserves_token_on_invalid_password(self):
        invalid_response = self.client.get(reverse("reset_your_password", args=["missing-token"]))
        self.assertRedirects(
            invalid_response,
            reverse("password_reset"),
            fetch_redirect_response=False,
        )

        self.configure_template_context()
        reset_token = "valid-reset-token"
        self.profile.password_reset_token = reset_token
        self.profile.save(update_fields=["password_reset_token"])
        response = self.client.post(
            reverse("reset_your_password", args=[reset_token]),
            {"new_password1": "short", "new_password2": "different"},
        )

        self.assertEqual(response.status_code, 200)
        self.profile.refresh_from_db()
        self.assertEqual(self.profile.password_reset_token, reset_token)

    def test_external_callbacks_do_not_create_debug_notifications(self):
        settings = {
            "bitcotasks_ptcapi": "api-token",
            "bitcotasks_api_key": "secret",
            "offerwallme_secret_key": "secret",
            "extraptc_currency_rate": "1",
            "extraptc_exp": "1",
            "website_total_tokens_claimed": "0",
        }
        for name, value in settings.items():
            self.set_setting(name, value)

        callback_data = {
            "subId": self.user.username,
            "transId": "callback-transaction",
            "reward": "5",
            "status": "1",
            "signature": "invalid-signature",
        }
        self.client.get(reverse("bitcotasks_callback"), callback_data)
        self.client.get(reverse("exofferwallme"), callback_data)

        self.assertFalse(Notification.objects.filter(username="Soul").exists())
