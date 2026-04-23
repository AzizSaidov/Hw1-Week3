from rest_framework import serializers
from django.contrib.auth import get_user_model
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken

from .models import *

User = get_user_model()


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ('phone_number', 'password', 'role')
        read_only_fields = ('role',)

    def create(self, validated_data):
        phone_number = validated_data['phone_number']
        user = User.objects.create_user(
            username=phone_number,
            phone_number=phone_number,
            password=validated_data['password']
        )
        return user


class LoginSerializer(serializers.Serializer):
    phone_number = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = User.objects.filter(phone_number=data['phone_number']).first()

        if not user:
            raise serializers.ValidationError("Invalid phone number or password.")

        user = authenticate(username=user.username, password=data['password'])

        if not user:
            raise serializers.ValidationError("Invalid phone number or password.")

        refresh = RefreshToken.for_user(user)

        return {
            'refresh': str(refresh),
            'access': str(refresh.access_token),
        }














class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'phone_number', 'role', 'is_staff', 'is_superuser', 'is_active')
        read_only_fields = ('phone_number', 'is_staff', 'is_superuser', 'is_active')


class CreateAccountSerializer(serializers.ModelSerializer):
    class Meta:
        model = Account
        fields = ('id', 'user', 'first_name', 'last_name', 'passport_id')

    def validate_user(self, user):
        if self.instance and self.instance.user == user:
            return user

        if Account.objects.filter(user=user).exists():
            raise serializers.ValidationError("This user already has an account.")

        return user





class AccountSerializer(serializers.ModelSerializer):
    class Meta:
        model = Account
        fields = ('id', 'first_name', 'last_name', 'passport_id', 'balance')


class CreateMyAccountSerializer(serializers.ModelSerializer):
    class Meta:
        model = Account
        fields = ('id', 'first_name', 'last_name', 'passport_id')


class CardSerializer(serializers.ModelSerializer):
    account = serializers.SerializerMethodField()

    class Meta:
        model = Card
        fields = ('id', 'account', 'card_number', 'balance')
        read_only_fields = ('balance',)

    def get_account(self, obj):
        return {
            'id': obj.account.id,
            'full_name': str(obj.account),
        }




class CreateDepositSerializer(serializers.Serializer):
    card_number = serializers.CharField()
    amount = serializers.DecimalField(max_digits=14, decimal_places=2)
    percent = serializers.DecimalField(max_digits=5, decimal_places=2)


class DepositSerializer(serializers.ModelSerializer):
    card = serializers.SerializerMethodField()

    class Meta:
        model = Deposit
        fields = ('id', 'card', 'amount', 'percent')

    def get_card(self, obj):
        return {
            'id': obj.card.id,
            'card_number': obj.card.card_number,
        }





class CreateCreditSerializer(serializers.Serializer):
    card_number = serializers.CharField()
    amount = serializers.DecimalField(max_digits=14, decimal_places=2)
    percent = serializers.DecimalField(max_digits=5, decimal_places=2)


class CreditSerializer(serializers.ModelSerializer):
    card = serializers.SerializerMethodField()

    class Meta:
        model = Credit
        fields = ('id', 'card', 'amount', 'percent')

    def get_card(self, obj):
        return {
            'id': obj.card.id,
            'card_number': obj.card.card_number,
        }





class IncomeSerializer(serializers.Serializer):
    card_number = serializers.CharField()
    amount = serializers.DecimalField(max_digits=14, decimal_places=2)
    description = serializers.CharField(required=False, allow_blank=True)


class WithdrawSerializer(serializers.Serializer):
    card_number = serializers.CharField()
    amount = serializers.DecimalField(max_digits=14, decimal_places=2)
    description = serializers.CharField(required=False, allow_blank=True)


class TransferSerializer(serializers.Serializer):
    card_number_1 = serializers.CharField()
    card_number_2 = serializers.CharField()
    amount = serializers.DecimalField(max_digits=14, decimal_places=2)
    description = serializers.CharField(required=False, allow_blank=True)


class TransactionSerializer(serializers.ModelSerializer):
    account_1 = serializers.SerializerMethodField()
    account_2 = serializers.SerializerMethodField()
    card_1 = serializers.SerializerMethodField()
    card_2 = serializers.SerializerMethodField()

    class Meta:
        model = Transaction
        fields = ('id', 'account_1', 'account_2', 'card_1', 'card_2', 'amount', 'type', 'description', 'current_balance_account_1', 'current_balance_account_2', 'created_at', )

    def get_account_1(self, obj):
        return {
            'id': obj.account_1.id,
            'full_name': str(obj.account_1),
        }

    def get_account_2(self, obj):
        if not obj.account_2:
            return None

        return {
            'id': obj.account_2.id,
            'full_name': str(obj.account_2),
        }

    def get_card_1(self, obj):
        if not obj.card_1:
            return None

        return {
            'id': obj.card_1.id,
            'card_number': obj.card_1.card_number,
        }

    def get_card_2(self, obj):
        if not obj.card_2:
            return None

        return {
            'id': obj.card_2.id,
            'card_number': obj.card_2.card_number,
        }
