from django.contrib.auth import get_user_model
from django.db.models import Q
from django.http import Http404

from rest_framework import permissions, status
from rest_framework.exceptions import ValidationError
from rest_framework.response import Response
from rest_framework.views import APIView

from rest_framework.generics import ( CreateAPIView, ListAPIView, ListCreateAPIView, RetrieveAPIView, RetrieveUpdateAPIView, RetrieveUpdateDestroyAPIView, )

from rest_framework_simplejwt.tokens import RefreshToken

from .models import *
from .permissions import AdminPermission, ClientPermission
from .serializers import *


User = get_user_model()



class RegisterView(CreateAPIView):
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]


class LoginView(CreateAPIView):
    serializer_class = LoginSerializer
    permission_classes = [permissions.AllowAny]

    def create(self, request, *args, **kwargs):
        serializer = LoginSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        return Response(serializer.validated_data)


class LogoutView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        try:
            refresh_token = request.data["refresh"]
            token = RefreshToken(refresh_token)
            token.blacklist()
            return Response(
                {"detail": "Logout successful"},
                status=status.HTTP_205_RESET_CONTENT
            )
        except Exception:
            return Response(
                {"detail": "Invalid token"},
                status=status.HTTP_400_BAD_REQUEST
            )










class UserListView(ListAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [AdminPermission]


class UserDetailView(RetrieveUpdateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [AdminPermission]





class AccountListCreateView(ListCreateAPIView):
    queryset = Account.objects.all()
    serializer_class = CreateAccountSerializer
    permission_classes = [AdminPermission]


class AccountDetailView(RetrieveUpdateDestroyAPIView):
    queryset = Account.objects.all()
    serializer_class = CreateAccountSerializer
    permission_classes = [AdminPermission]





class CardListView(ListAPIView):
    queryset = Card.objects.all()
    serializer_class = CardSerializer
    permission_classes = [AdminPermission]


class CardDetailView(RetrieveAPIView):
    queryset = Card.objects.all()
    serializer_class = CardSerializer
    permission_classes = [AdminPermission]





class DepositListView(ListAPIView):
    queryset = Deposit.objects.all()
    serializer_class = DepositSerializer
    permission_classes = [AdminPermission]


class DepositDetailView(RetrieveAPIView):
    queryset = Deposit.objects.all()
    serializer_class = DepositSerializer
    permission_classes = [AdminPermission]





class CreditListView(ListAPIView):
    queryset = Credit.objects.all()
    serializer_class = CreditSerializer
    permission_classes = [AdminPermission]


class CreditDetailView(RetrieveAPIView):
    queryset = Credit.objects.all()
    serializer_class = CreditSerializer
    permission_classes = [AdminPermission]





class TransactionListView(ListAPIView):
    queryset = Transaction.objects.all()
    serializer_class = TransactionSerializer
    permission_classes = [AdminPermission]


class TransactionDetailView(RetrieveAPIView):
    queryset = Transaction.objects.all()
    serializer_class = TransactionSerializer
    permission_classes = [AdminPermission]





class ClientMyAccountView(ListCreateAPIView):
    permission_classes = [ClientPermission]

    def get_serializer_class(self):
        if self.request.method == 'POST':
            return CreateMyAccountSerializer
        return AccountSerializer

    def get_object(self):
        obj = Account.objects.filter(user=self.request.user).first()

        if not obj:
            raise Http404

        return obj

    def get(self, request, *args, **kwargs):
        serializer = AccountSerializer(self.get_object())
        return Response(serializer.data)

    def perform_create(self, serializer):
        if Account.objects.filter(user=self.request.user).exists():
            raise ValidationError("This user already has an account.")

        serializer.save(user=self.request.user)





class ClientMyCardsView(ListCreateAPIView):
    serializer_class = CardSerializer
    permission_classes = [ClientPermission]

    def get_queryset(self):
        return Card.objects.filter(account__user=self.request.user)

    def perform_create(self, serializer):
        account = Account.objects.filter(user=self.request.user).first()

        if not account:
            raise ValidationError("Account not found.")

        serializer.save(account=account)


class ClientMyCardDetailView(RetrieveAPIView):
    serializer_class = CardSerializer
    permission_classes = [ClientPermission]

    def get_object(self):
        obj = Card.objects.filter(pk=self.kwargs["pk"]).first()

        if not obj:
            raise Http404

        if obj.account.user != self.request.user:
            raise Http404

        return obj





class ClientMyDepositsView(ListCreateAPIView):
    serializer_class = CreateDepositSerializer
    permission_classes = [ClientPermission]

    def get_serializer_class(self):
        if self.request.method == 'POST':
            return CreateDepositSerializer
        return DepositSerializer

    def get_queryset(self):
        return Deposit.objects.filter(card__account__user=self.request.user)

    def perform_create(self, serializer):
        card = Card.objects.filter(card_number=serializer.validated_data['card_number']).first()
        amount = serializer.validated_data['amount']
        percent = serializer.validated_data['percent']

        if not card or card.account.user != self.request.user:
            raise Http404
        if amount <= 0:
            raise ValidationError("Amount must be greater than zero.")
        if card.balance < amount:
            raise ValidationError("Not enough money on card.")

        card.balance -= amount
        card.account.balance -= amount
        card.account.save()
        card.save()
        Deposit.objects.create(card=card, amount=amount, percent=percent)
        Transaction.objects.create(account_1=card.account, card_1=card, amount=amount, type='deposit', current_balance_account_1=card.account.balance)


class ClientMyDepositDetailView(RetrieveAPIView):
    serializer_class = DepositSerializer
    permission_classes = [ClientPermission]

    def get_object(self):
        obj = Deposit.objects.filter(pk=self.kwargs["pk"]).first()

        if not obj:
            raise Http404

        if obj.card.account.user != self.request.user:
            raise Http404

        return obj





class ClientMyCreditsView(ListCreateAPIView):
    serializer_class = CreateCreditSerializer
    permission_classes = [ClientPermission]

    def get_serializer_class(self):
        if self.request.method == 'POST':
            return CreateCreditSerializer
        return CreditSerializer

    def get_queryset(self):
        return Credit.objects.filter(card__account__user=self.request.user)

    def perform_create(self, serializer):
        card = Card.objects.filter(card_number=serializer.validated_data['card_number']).first()
        amount = serializer.validated_data['amount']
        percent = serializer.validated_data['percent']

        if not card or card.account.user != self.request.user:
            raise Http404
        if amount <= 0:
            raise ValidationError("Amount must be greater than zero.")

        card.balance += amount
        card.account.balance += amount
        card.account.save()
        card.save()
        Credit.objects.create(card=card, amount=amount, percent=percent)
        Transaction.objects.create(account_1=card.account, card_1=card, amount=amount, type='credit', current_balance_account_1=card.account.balance)


class ClientMyCreditDetailView(RetrieveAPIView):
    serializer_class = CreditSerializer
    permission_classes = [ClientPermission]

    def get_object(self):
        obj = Credit.objects.filter(pk=self.kwargs["pk"]).first()

        if not obj:
            raise Http404

        if obj.card.account.user != self.request.user:
            raise Http404

        return obj





def get_client_transactions(user):
    return Transaction.objects.filter(Q(account_1__user=user) | Q(account_2__user=user)).distinct().order_by('-created_at')


class ClientIncomeView(CreateAPIView):
    serializer_class = IncomeSerializer
    permission_classes = [ClientPermission]

    def perform_create(self, serializer):
        card = Card.objects.filter(card_number=serializer.validated_data['card_number']).first()

        if not card or card.account.user != self.request.user:
            raise Http404

        amount = serializer.validated_data['amount']
        if amount <= 0:
            raise ValidationError("Amount must be greater than zero.")

        card.balance += amount
        card.account.balance += amount
        card.account.save()
        card.save()
        Transaction.objects.create(account_1=card.account, card_1=card, amount=amount, type='income', description=serializer.validated_data.get('description', ''), current_balance_account_1=card.account.balance)


class ClientWithdrawView(CreateAPIView):
    serializer_class = WithdrawSerializer
    permission_classes = [ClientPermission]

    def perform_create(self, serializer):
        card = Card.objects.filter(card_number=serializer.validated_data['card_number']).first()

        if not card or card.account.user != self.request.user:
            raise Http404

        amount = serializer.validated_data['amount']
        if amount <= 0:
            raise ValidationError("Amount must be greater than zero.")
        if card.balance < amount:
            raise ValidationError("Not enough money.")

        card.balance -= amount
        card.account.balance -= amount
        card.account.save()
        card.save()
        Transaction.objects.create(account_1=card.account, card_1=card, amount=amount, type='withdraw', description=serializer.validated_data.get('description', ''), current_balance_account_1=card.account.balance)


class ClientTransferView(CreateAPIView):
    serializer_class = TransferSerializer
    permission_classes = [ClientPermission]

    def perform_create(self, serializer):
        card_1 = Card.objects.filter(card_number=serializer.validated_data['card_number_1']).first()
        card_2 = Card.objects.filter(card_number=serializer.validated_data['card_number_2']).first()
        amount = serializer.validated_data['amount']

        if not card_1 or card_1.account.user != self.request.user:
            raise Http404
        if not card_2:
            raise ValidationError("Receiver card not found.")
        if amount <= 0:
            raise ValidationError("Amount must be greater than zero.")
        if card_1 == card_2:
            raise ValidationError("You cannot transfer to the same card.")
        if card_1.balance < amount:
            raise ValidationError("Not enough money.")

        card_1.balance -= amount
        card_2.balance += amount
        card_1.save()
        card_2.save()

        if card_1.account != card_2.account:
            card_1.account.balance -= amount
            card_2.account.balance += amount
            card_1.account.save()
            card_2.account.save()

        Transaction.objects.create(account_1=card_1.account, account_2=card_2.account, card_1=card_1, card_2=card_2, amount=amount, type='transfer', description=serializer.validated_data.get('description', ''), current_balance_account_1=card_1.account.balance, current_balance_account_2=card_2.account.balance)


class ClientTransactionHistoryView(ListAPIView):
    serializer_class = TransactionSerializer
    permission_classes = [ClientPermission]

    def get_queryset(self):
        return get_client_transactions(self.request.user)


class ClientTransactionHistoryDetailView(RetrieveAPIView):
    serializer_class = TransactionSerializer
    permission_classes = [ClientPermission]

    def get_object(self):
        obj = get_client_transactions(self.request.user).filter(pk=self.kwargs["pk"]).first()

        if not obj:
            raise Http404

        return obj
