from django.urls import path
from rest_framework_simplejwt.views import (
    TokenRefreshView
)

from .views import *


urlpatterns = [
    path('api/register/', RegisterView.as_view(), name='register'),
    path('api/login/', LoginView.as_view(), name='login'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('api/logout/', LogoutView.as_view(), name='logout'),


    path('adminn/users/', UserListView.as_view()),
    path('adminn/users/<int:pk>/', UserDetailView.as_view()),

    path('adminn/accounts/', AccountListCreateView.as_view()),
    path('adminn/accounts/<int:pk>/', AccountDetailView.as_view()),

    path('adminn/cards/', CardListView.as_view()),
    path('adminn/cards/<int:pk>/', CardDetailView.as_view()),

    path('adminn/deposits/', DepositListView.as_view()),
    path('adminn/deposits/<int:pk>/', DepositDetailView.as_view()),

    path('adminn/credits/', CreditListView.as_view()),
    path('adminn/credits/<int:pk>/', CreditDetailView.as_view()),

    path('adminn/transactions/', TransactionListView.as_view()),
    path('adminn/transactions/<int:pk>/', TransactionDetailView.as_view()),


    path('my/account/', ClientMyAccountView.as_view()),

    path('my/cards/', ClientMyCardsView.as_view()),
    path('my/cards/<int:pk>/', ClientMyCardDetailView.as_view()),

    path('my/deposits/', ClientMyDepositsView.as_view()),
    path('my/deposits/<int:pk>/', ClientMyDepositDetailView.as_view()),

    path('my/credits/', ClientMyCreditsView.as_view()),
    path('my/credits/<int:pk>/', ClientMyCreditDetailView.as_view()),

    path('my/transactions/income/', ClientIncomeView.as_view()),
    path('my/transactions/withdraw/', ClientWithdrawView.as_view()),
    path('my/transactions/transfer/', ClientTransferView.as_view()),
    path('my/transactions/history/', ClientTransactionHistoryView.as_view()),
    path('my/transactions/history/<int:pk>/', ClientTransactionHistoryDetailView.as_view()),
]
