from django.shortcuts import render

def home(request): 
    context = {
        'title': 'home',
        'features': ['Django', 'HTML', 'Python'],
    }
    return render(request, 'home.html', context)

def about(request): 
    return render(request, 'about.html', {"title": "About"}) 