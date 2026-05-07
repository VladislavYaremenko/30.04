from django.shortcuts import render
def english(request):
    return render(request, 'song.html', {
        'title': 'English',
        'song': 'English text'
    })


def french(request):
    return render(request, 'song.html', {
        'title': 'French',
        'song': 'French text'
    })


def german(request):
    return render(request, 'song.html', {
        'title': 'German',
        'song': 'German text'
    })


def spanish(request):
    return render(request, 'song.html', {
        'title': 'Spanish',
        'song': 'Spanish text'
    })