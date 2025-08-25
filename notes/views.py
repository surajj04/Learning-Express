from django.contrib.auth.decorators import login_required
from django.shortcuts import render


# Create your views here.
def home(request):
    return render(request, 'index.html')


@login_required
def notes(request):
    return render(request, 'notes/notes.html')


@login_required
def view_note(request, id):
    print(id)
    return render(request, 'notes/viewnote.html')


@login_required
def create_note(request):
    return render(request, 'notes/createnote.html')
