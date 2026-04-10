from django.views.generic import ListView, DetailView
from .models import Show


class ShowList(ListView):
    model = Show
    template_name = 'shows/show_list.html'


class ShowDetail(DetailView):
    model = Show
    template_name = 'shows/show_detail.html'