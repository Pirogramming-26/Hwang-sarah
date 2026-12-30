from django.db import models


class Director(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name


class Review(models.Model):
    GENRE_CHOICES = [
        ('Action', '액션'),
        ('Comedy', '코미디'),
        ('Drama', '드라마'),
        ('Romance', '로맨스'),
        ('Thriller', '스릴러'),
        ('SF', 'SF'),
        ('Animation', '애니메이션'),
        ('Horror', '공포'),
        ('Musical', '뮤지컬'),
        ('Fantasy', '판타지'),
    ]

    title = models.CharField(max_length=100)
    release_year = models.IntegerField()
    director = models.ForeignKey(Director, on_delete=models.CASCADE, related_name='reviews')
    actors = models.CharField(max_length=200)
    genre = models.CharField(max_length=20, choices=GENRE_CHOICES)
    rating = models.FloatField()
    running_time = models.IntegerField()
    content = models.TextField()

    def __str__(self):
        return self.title