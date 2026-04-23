from django.db import models
from django.contrib.auth.models import AbstractUser


class CustomUser(AbstractUser):
    phone_number = models.CharField(max_length=20, unique=True)
    role = models.CharField(
        max_length=20,
        choices=(('client', 'Client'), ('admin', 'Admin')),
        default='client',
    )

    def __str__(self):
        return self.phone_number
    

class Account(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE, related_name='account')
    first_name = models.CharField(max_length=50, blank=True)
    last_name = models.CharField(max_length=50, blank=True)
    passport_id = models.CharField(max_length=30, unique=True)
    balance = models.DecimalField(max_digits=14, decimal_places=2, default=0)

    def __str__(self):
        full_name = f'{self.first_name} {self.last_name}'.strip()
        return full_name or f'Account {self.pk}'



class Transaction(models.Model):
    account_1 = models.ForeignKey(Account, on_delete=models.CASCADE, related_name='acc1')
    account_2 = models.ForeignKey(Account, on_delete=models.CASCADE, related_name='acc2', null=True, blank=True)
    card_1 = models.ForeignKey('Card', on_delete=models.CASCADE, related_name='card1', null=True, blank=True)
    card_2 = models.ForeignKey('Card', on_delete=models.CASCADE, related_name='card2', null=True, blank=True)
    amount = models.DecimalField(max_digits=14, decimal_places=2)
    type = models.CharField(
        max_length=20,
        choices=(
            ('transfer', 'Transfer'),
            ('income', 'Income'),
            ('deposit', 'Deposit'),
            ('withdraw', 'Withdraw'),
            ('credit', 'Credit'),
        ),
    )
    description = models.TextField(blank=True)
    current_balance_account_1 = models.DecimalField(max_digits=14, decimal_places=2)
    current_balance_account_2 = models.DecimalField(max_digits=14, decimal_places=2, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)



class Card(models.Model):
    account = models.ForeignKey(Account, on_delete=models.CASCADE, related_name='cards')
    card_number = models.CharField(max_length=19, unique=True)
    balance = models.DecimalField(max_digits=14, decimal_places=2, default=0)

    def __str__(self):
        return self.card_number



class Deposit(models.Model):
    card = models.ForeignKey(Card, on_delete=models.CASCADE, related_name='deposits')
    amount = models.DecimalField(max_digits=14, decimal_places=2)
    percent = models.DecimalField(max_digits=5, decimal_places=2)


class Credit(models.Model):
    card = models.ForeignKey(Card, on_delete=models.CASCADE, related_name='credits')
    amount = models.DecimalField(max_digits=14, decimal_places=2)
    percent = models.DecimalField(max_digits=5, decimal_places=2)
