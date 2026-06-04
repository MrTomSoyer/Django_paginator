import csv

from django.core import paginator
from django.core.paginator import Paginator
from django.shortcuts import render, redirect
from django.urls import reverse

from pagination.settings import BUS_STATION_CSV


def index(request):
    return redirect(reverse('bus_stations'))


def bus_stations(request):
    page = request.GET.get('page', 1)
    with open(BUS_STATION_CSV, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        data = list(reader)

    paginator = Paginator(data, 30)
    # получите текущую страницу и передайте ее в контекст
    # также передайте в контекст список станций на странице

    context = {
         'bus_stations': paginator.get_page(page),
         'page': paginator.get_page(page),
    }
    return render(request, 'stations/index.html', context)
