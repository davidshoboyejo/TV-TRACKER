from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from .models import Show
from pages.models import Page
from django.contrib.auth.mixins import LoginRequiredMixin




class ShowList(ListView):
    model = Show
    template_name = 'shows/show_list.html'

    def get_queryset(self):
        return Show.objects.all()

    def get_context_data(self):
        context = super().get_context_data()
        context['page_list'] = Page.objects.all().order_by('title')
        return context
    


class ShowDetail(DetailView):
    model = Show
    template_name = 'shows/show_detail.html'


class ShowCreate(LoginRequiredMixin, CreateView):
    model = Show
    template_name = 'shows/show_form.html'
    fields = ['title', 'description', 'first_aired', 'genre', 'image']
    success_url = reverse_lazy('show_list')

    def form_valid(self, form):
        form.instance.created_by = self.request.user
        return super().form_valid(form)



class ShowUpdate(LoginRequiredMixin, UpdateView):
    model = Show
    template_name = 'shows/show_form.html'
    fields = ['title', 'description', 'first_aired', 'genre', 'image']
    success_url = reverse_lazy('show_list')




class ShowDelete(LoginRequiredMixin, DeleteView):
    model = Show
    template_name = 'shows/show_confirm_delete.html'
    success_url = reverse_lazy('show_list')