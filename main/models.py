from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
# Create your models here.


class Country(models.Model):
    name = models.CharField(null=True, blank=True)

    def __str__(self):
        return self.name


class Season(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Club(models.Model):
    name = models.CharField(max_length=100)
    logo = models.ImageField(upload_to="clubs/", null=True, blank=True)
    president = models.CharField(max_length=100, null=True, blank=True)
    coach = models.CharField(max_length=100, null=True, blank=True)
    found_date = models.DateField(null=True, blank=True)
    country = models.ForeignKey(Country, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return self.name


class Player(models.Model):
    name = models.CharField(max_length=100)
    number = models.PositiveSmallIntegerField(
        validators=[
            MinValueValidator(1),
            MaxValueValidator(99)
        ]
    )
    position = models.CharField(max_length=100, blank=True, null=True)
    price = models.FloatField(blank=True, null=True)
    birth_date = models.DateField(blank=True, null=True)

    club = models.ForeignKey(Club, on_delete=models.SET_NULL, null=True, blank=True)
    country = models.ForeignKey(Country, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return self.name

class Transfer(models.Model):
    player = models.ForeignKey(Player, on_delete=models.CASCADE)
    old_club = models.ForeignKey(Club, on_delete=models.CASCADE, related_name='export_transfer')
    new_club = models.ForeignKey(Club, on_delete=models.CASCADE, related_name='import_transfer')
    price = models.FloatField()
    price_tft = models.FloatField(blank=True, null=True)
    season = models.ForeignKey(Season, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return f"{self.player.name}: {self.old_club.name} -> {self.new_club.name}"

