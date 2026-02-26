"""
URL configuration for core project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from main.views import *


urlpatterns = [
    path('admin/', admin.site.urls),

    path('', HomeView.as_view(), name='home'),

    path('clubs/', ClubsView.as_view(), name='clubs'),

    path('clubs/<int:pk>/', ClubDetailView.as_view(), name='club-details'),

    path('latest-transfers/', LatestTransfers.as_view(), name='latest-transfers'),

    path('players/', PlayersView.as_view(), name='players'),

    path('u_20_players/', U_20_PlayersView.as_view(), name='u_20_players'),

    path('tryouts/', TryoutsView.as_view(), name='tryouts'),

    path('about/', AboutView.as_view(), name='about'),

    path('stats/', StatsView.as_view(), name='stats'),

    path('stats/150-accurate-predictions/', Top150AccuratePredictions.as_view(), name='150-accurate-predictions'),

    path('stats/clubs-by-expenditure', ClubsByExpenditureView.as_view(), name='clubs-by-expenditure'),

    path('stats/clubs-by-income', ClubsByIncomeView.as_view(), name='clubs-by-income'),

    path('stats/transfer-records', TransferRecordsView.as_view(), name='transfer-records'),
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
