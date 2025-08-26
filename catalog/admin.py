from django.contrib import admin
from .models import Artist, Album, Song, AlbumSong


@admin.register(Artist)
class ArtistAdmin(admin.ModelAdmin):
    list_display = ['name', 'albums_count', 'created_at']
    search_fields = ['name']
    ordering = ['name']
    
    def albums_count(self, obj):
        return obj.albums.count()
    albums_count.short_description = 'Количество альбомов'


@admin.register(Album)
class AlbumAdmin(admin.ModelAdmin):
    list_display = ['title', 'artist', 'release_year', 'songs_count', 'created_at']
    list_filter = ['release_year', 'artist']
    search_fields = ['title', 'artist__name']
    ordering = ['-release_year', 'title']
    
    def songs_count(self, obj):
        return obj.album_songs.count()
    songs_count.short_description = 'Количество песен'


@admin.register(Song)
class SongAdmin(admin.ModelAdmin):
    list_display = ['title', 'albums_count', 'created_at']
    search_fields = ['title']
    ordering = ['title']
    
    def albums_count(self, obj):
        return obj.album_songs.count()
    albums_count.short_description = 'Количество альбомов'


@admin.register(AlbumSong)
class AlbumSongAdmin(admin.ModelAdmin):
    list_display = ['album', 'song', 'track_number', 'created_at']
    list_filter = ['album__artist', 'album']
    search_fields = ['album__title', 'song__title']
    ordering = ['album', 'track_number']
