from django.shortcuts import render
from django.http import HttpResponse
from .models import Page




def index(request):
    return render(request, 'home.html')




def page(request, pagename):

    pagename = '/' + pagename
    pg = Page.objects.get(permalink=pagename)

    context = {
        'title': pg.title,
        'content': pg.bodytext,
        'last_updated': pg.update_date,
    
    }
    return render(request, 'page.html', context)