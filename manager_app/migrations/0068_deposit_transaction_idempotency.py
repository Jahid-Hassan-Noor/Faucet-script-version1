from django.db import migrations, models


def register_existing_deposit_transactions(apps, schema_editor):
    DepositHistory = apps.get_model('manager_app', 'Deposit_history')
    DepositTransaction = apps.get_model('manager_app', 'Deposit_transaction')
    database = schema_editor.connection.alias
    transaction_ids = DepositHistory.objects.using(database).exclude(
        transaction_id__isnull=True,
    ).exclude(
        transaction_id='',
    ).values_list('transaction_id', flat=True).distinct()

    batch = []
    for transaction_id in transaction_ids.iterator():
        batch.append(DepositTransaction(transaction_id=transaction_id))
        if len(batch) == 1000:
            DepositTransaction.objects.using(database).bulk_create(
                batch,
                ignore_conflicts=True,
            )
            batch = []
    if batch:
        DepositTransaction.objects.using(database).bulk_create(
            batch,
            ignore_conflicts=True,
        )


class Migration(migrations.Migration):

    dependencies = [
        ('manager_app', '0067_alter_iframe_option_token_cost_and_more'),
    ]

    operations = [
        migrations.CreateModel(
            name='Deposit_transaction',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('transaction_id', models.CharField(max_length=200, unique=True)),
            ],
        ),
        migrations.RunPython(register_existing_deposit_transactions, migrations.RunPython.noop),
    ]
