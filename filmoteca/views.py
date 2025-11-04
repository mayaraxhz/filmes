from django.shortcuts import render
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .forms import FilmeForm
from .models import Filme

class FilmeListView(ListView):
    model = Filme
    template_name = 'filme/list.html'
    context_object_name = 'filme'

class FilmeDetailView(DetailView):
    model = Filme
    template_name = 'filme/detail.html'
    context_object_name = 'filme'

class FilmeCreateView(CreateView):
    model = Filme
    form_class = FilmeForm
    template_name = 'filme/form.html'
    success_url = reverse_lazy('filme_list')

class FilmeUpdateView(UpdateView):
    model = Filme
    form_class = FilmeForm
    template_name = 'filme/form.html'
    success_url = reverse_lazy('filme_list')

class FilmeDeleteView(DeleteView):
    model = Filme
    template_name = 'filme/delete.html'
    success_url = reverse_lazy('filme_list')
