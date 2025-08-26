import pytest
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.test_settings')
django.setup()

from catalog.models import Artist, Album, Song, AlbumSong


@pytest.fixture
def artist():
    return Artist.objects.create(name="The Beatles")


@pytest.fixture
def album(artist):
    return Album.objects.create(
        title="Abbey Road",
        artist=artist,
        release_year=1969
    )


@pytest.fixture
def song():
    return Song.objects.create(title="Come Together")


@pytest.fixture
def album_song(album, song):
    return AlbumSong.objects.create(
        album=album,
        song=song,
        track_number=1
    )


@pytest.fixture
def sample_data():
    beatles = Artist.objects.create(name="The Beatles")
    queen = Artist.objects.create(name="Queen")
    
    abbey_road = Album.objects.create(
        title="Abbey Road",
        artist=beatles,
        release_year=1969
    )
    night_at_opera = Album.objects.create(
        title="A Night at the Opera",
        artist=queen,
        release_year=1975
    )
    
    come_together = Song.objects.create(title="Come Together")
    bohemian_rhapsody = Song.objects.create(title="Bohemian Rhapsody")
    
    AlbumSong.objects.create(
        album=abbey_road,
        song=come_together,
        track_number=1
    )
    AlbumSong.objects.create(
        album=night_at_opera,
        song=bohemian_rhapsody,
        track_number=11
    )
    
    return {
        'artists': [beatles, queen],
        'albums': [abbey_road, night_at_opera],
        'songs': [come_together, bohemian_rhapsody],
        'album_songs': AlbumSong.objects.all()
    }
