from django.contrib import admin
from .models import (
    UserProfile, Category, Genre, Country, Director, Actor,
    Movie, MovieLanguages, Moments, Rating, Review, ReviewLike,
    Favorite, FavoriteMovie, History
)

class GenreInline(admin.TabularInline):
    model = Genre
    extra = 1

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['category_name']
    inlines = [GenreInline]

class MovieLanguagesInline(admin.TabularInline):
    model = MovieLanguages
    extra = 1

class MomentsInline(admin.TabularInline):
    model = Moments
    extra = 1

@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    list_display = ['movie_name', 'year', 'director', 'genre', 'status_movie']
    inlines = [MovieLanguagesInline, MomentsInline]
    search_fields = ['movie_name', 'director__director_name', 'genre__genre_name']
    list_filter = ['status_movie', 'year', 'genre']

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ['username', 'first_name', 'last_name', 'age', 'status']
    search_fields = ['username', 'first_name', 'last_name']
    list_filter = ['status', 'age']

@admin.register(Director)
class DirectorAdmin(admin.ModelAdmin):
    list_display = ['director_name', 'director_age']

@admin.register(Actor)
class ActorAdmin(admin.ModelAdmin):
    list_display = ['actor_name', 'actor_age']

@admin.register(Country)
class CountryAdmin(admin.ModelAdmin):
    list_display = ['country_name']

@admin.register(Rating)
class RatingAdmin(admin.ModelAdmin):
    list_display = ['user', 'movie', 'stars', 'created_date']

@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ['user', 'movie', 'parent', 'created_date']

@admin.register(ReviewLike)
class ReviewLikeAdmin(admin.ModelAdmin):
    list_display = ['review', 'user', 'like']

@admin.register(Favorite)
class FavoriteAdmin(admin.ModelAdmin):
    list_display = ['user']

@admin.register(FavoriteMovie)
class FavoriteMovieAdmin(admin.ModelAdmin):
    list_display = ['favorite', 'movie']

@admin.register(History)
class HistoryAdmin(admin.ModelAdmin):
    list_display = ['user', 'movie', 'viewed_at']