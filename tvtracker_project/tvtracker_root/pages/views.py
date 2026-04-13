from django.shortcuts import render
from django.http import HttpResponse
from .models import Page
from .forms import ContactForm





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


def contact(request):

    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
          
            return render(request, 'contact_success.html')
   
   
    else:
        form = ContactForm()

    return render(request, 'contact.html', {'form': form})



def contact_success(request):

    return render(request, 'contact_success.html')