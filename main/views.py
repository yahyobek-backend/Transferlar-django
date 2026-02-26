from django.shortcuts import render, get_object_or_404
from django.db.models.functions import Abs
from django.db.models import F, ExpressionWrapper, Sum
from django import views
from .models import *

# Create your views here.

class HomeView(views.View):
    def get(self, request):
        return render(request, 'index.html')

class ClubsView(views.View):
    def get(self, request):
        clubs = Club.objects.all()

        country = request.GET.get('country')
        if country is not None:
            clubs = clubs.filter(country__name=country)
        context = {
            'clubs': clubs
        }
        return render(request, 'clubs.html', context)

class ClubDetailView(views.View):
    def get(self, request, pk):
        club = get_object_or_404(Club, id=pk)
        context = {
            'club': club
        }
        return render(request, 'club-details.html', context)

class LatestTransfers(views.View):
    def get(self, request):
        transfers = Transfer.objects.filter(season=Season.objects.last())
        context = {
            'transfers': transfers
        }
        return render(request, 'latest-transfers.html', context)

class PlayersView(views.View):
    def get(self, request):
        players = Player.objects.order_by('-price').all()
        context = {
            'players': players
        }
        return render(request, 'players.html', context)


class U_20_PlayersView(views.View):
    def get(self, request):
        players = Player.objects.filter(birth_date__year__gte=2006)
        context = {
            'players': players
        }
        return render(request, 'U-20 players.html', context)


class TryoutsView(views.View):
    def get(self, request):
        return render(request, 'tryouts.html')

class AboutView(views.View):
    def get(self, request):
        return render(request, 'about.html')

class StatsView(views.View):
    def get(self, request):
        return render(request, 'stats.html')

class Top150AccuratePredictions(views.View):
    def get(self, request):
        transfers = Transfer.objects.exclude(price_tft__isnull=True).annotate(
            percent_diff=Abs((F('price') - F('price_tft')) / F('price_tft') * 100)
        ).order_by('percent_diff')

        context = {
            'transfers': transfers
        }
        return render(request, 'stats/150-accurate-predictions.html', context)


class ClubsByExpenditureView(views.View):
    def get(self, request):
        clubs = Club.objects.annotate(
            total_spent=Sum('import_transfer__price')
        ).exclude(total_spent__isnull=True).order_by('-total_spent')

        context = {
            'clubs': clubs
        }
        return render(request, 'stats/top-50-clubs-by-expenditure.html', context)

class ClubsByIncomeView(views.View):
    def get(self, request):
        clubs = Club.objects.annotate(
            total_spent=Sum('export_transfer__price')
        ).exclude(total_spent__isnull=True).order_by('-total_spent')

        context = {
            'clubs': clubs
        }
        return render(request, 'stats/top-50-clubs-by-income.html', context)

class TransferRecordsView(views.View):
    def get(self, request):
        transfers = Transfer.objects.all().filter(price__gte=50).order_by('-price')
        context = {
            'transfers': transfers
        }
        return render(request, 'stats/transfer-records.html', context)