from django.shortcuts import render
from django.views.generic import TemplateView


class HomeTemplatesView(TemplateView):
    template_name = 'pages/home.html'

class ContactTemplatesView(TemplateView):
    template_name = 'pages/contact.html'

class AboutTemplatesView(TemplateView):
    template_name = 'pages/about.html'
