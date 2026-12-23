from datetime import date, timedelta
from unittest.mock import Mock, patch

from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from home.models import Profile, Setting
from manager_app.models import Deposit_history, Deposit_transaction, Feature
from user_app.models import Lottery_ticket, Share


class HighImpactBalanceFlowTests(TestCase):
    def setUp(self):
        Setting.objects.create(setting_name="email_verification", setting_value="off")
        self.user = User.objects.create_user(username="testuser", password="test-password")
        self.profile = Profile.objects.get(user=self.user)
        self.client.force_login(self.user)

    def set_setting(self, name, value):
        Setting.objects.create(setting_name=name, setting_value=str(value))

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
