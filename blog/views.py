from django.shortcuts import render

# Create your views here.

posts = [
    {
        'author': 'Lavdrim',
        'title': 'My First Post',
        'content': 'First Post Content',
        'date': '2 Oct, 2025'
    },
    {
        'author': 'Betim',
        'title': 'My Second Post',
        'content': 'Second Post Content',
        'date': '29 Sep, 2025'
    },
]

def home(request):
    context = {
        'posts': posts
    }
    return render(request, 'blog/home.html', context)

def about(request):
    return render(request, 'blog/about.html', {'title': 'About Page'})