from django.shortcuts import render, get_object_or_404
from .models import Director, Review


def review_list(request):
    sort = request.GET.get('sort', '')
    genre = request.GET.get('genre', '')
    q = request.GET.get('q', '')

    reviews = Review.objects.all()

    if q:
        reviews = reviews.filter(title__contains=q)

    if genre:
        reviews = reviews.filter(genre=genre)

    if sort == 'title':
        reviews = reviews.order_by('title')
    elif sort == 'rating':
        reviews = reviews.order_by('-rating')
    elif sort == 'running_time':
        reviews = reviews.order_by('running_time')

    context = {
        'reviews': reviews,
        'genres': Review.GENRE_CHOICES,
        'sort': sort,
        'genre': genre,
        'q': q,
    }
    return render(request, 'movies/review_list.html', context)

def review_detail(request, pk):
    review = get_object_or_404(Review, pk=pk)
    hours = review.running_time // 60
    minutes = review.running_time % 60

    context = {
        'review': review,
        'hours': hours,
        'minutes': minutes,
    }
    return render(request, 'movies/review_detail.html', context)


def director_detail(request, pk):
    director = get_object_or_404(Director, pk=pk)
    reviews = director.reviews.all()

    context = {
        'director': director,
        'reviews': reviews,
    }
    return render(request, 'movies/director_detail.html', context)