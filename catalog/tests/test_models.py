import pytest
from django.db import IntegrityError
from django.test import TestCase
from catalog.models import Artist, Album, Song, AlbumSong


@pytest.mark.django_db
class TestArtistModel(TestCase):

    def test_create_artist(self):
        artist = Artist.objects.create(name="The Beatles")
        self.assertEqual(artist.name, "The Beatles")
        self.assertIsNotNone(artist.created_at)
        self.assertIsNotNone(artist.updated_at)

    def test_artist_str_representation(self):
        artist = Artist.objects.create(name="Queen")
        self.assertEqual(str(artist), "Queen")

    def test_artist_ordering(self):
        artist2 = Artist.objects.create(name="Queen")
        artist1 = Artist.objects.create(name="The Beatles")
        
        artists = list(Artist.objects.all())
        self.assertIn(artist1, artists)
        self.assertIn(artist2, artists)
        self.assertEqual(len(artists), 2)


@pytest.mark.django_db
class TestAlbumModel(TestCase):

    def setUp(self):
        self.artist = Artist.objects.create(name="The Beatles")

    def test_create_album(self):
        album = Album.objects.create(
            title="Abbey Road",
            artist=self.artist,
            release_year=1969
        )
        self.assertEqual(album.title, "Abbey Road")
        self.assertEqual(album.artist, self.artist)
        self.assertEqual(album.release_year, 1969)

    def test_album_str_representation(self):
        album = Album.objects.create(
            title="Abbey Road",
            artist=self.artist,
            release_year=1969
        )
        expected = "Abbey Road - The Beatles (1969)"
        self.assertEqual(str(album), expected)

    def test_album_ordering(self):
        album1 = Album.objects.create(
            title="Abbey Road",
            artist=self.artist,
            release_year=1969
        )
        album2 = Album.objects.create(
            title="Let It Be",
            artist=self.artist,
            release_year=1970
        )
        
        albums = Album.objects.all()
        self.assertEqual(albums[0], album2)  # 1970
        self.assertEqual(albums[1], album1)  # 1969

    def test_unique_together_constraint(self):
        Album.objects.create(
            title="Abbey Road",
            artist=self.artist,
            release_year=1969
        )
        
        Album.objects.create(
            title="Abbey Road",
            artist=self.artist,
            release_year=1970
        )
        
        with self.assertRaises(IntegrityError):
            Album.objects.create(
                title="Abbey Road",
                artist=self.artist,
                release_year=1969
            )


@pytest.mark.django_db
class TestSongModel(TestCase):

    def test_create_song(self):
        song = Song.objects.create(title="Come Together")
        self.assertEqual(song.title, "Come Together")
        self.assertIsNotNone(song.created_at)
        self.assertIsNotNone(song.updated_at)

    def test_song_str_representation(self):
        song = Song.objects.create(title="Come Together")
        self.assertEqual(str(song), "Come Together")

    def test_song_ordering(self):
        song2 = Song.objects.create(title="Something")
        song1 = Song.objects.create(title="Come Together")
        
        songs = Song.objects.all()
        self.assertEqual(songs[0], song1)  # Come Together
        self.assertEqual(songs[1], song2)  # Something


@pytest.mark.django_db
class TestAlbumSongModel(TestCase):

    def setUp(self):
        self.artist = Artist.objects.create(name="The Beatles")
        self.album = Album.objects.create(
            title="Abbey Road",
            artist=self.artist,
            release_year=1969
        )
        self.song = Song.objects.create(title="Come Together")

    def test_create_album_song(self):
        album_song = AlbumSong.objects.create(
            album=self.album,
            song=self.song,
            track_number=1
        )
        self.assertEqual(album_song.album, self.album)
        self.assertEqual(album_song.song, self.song)
        self.assertEqual(album_song.track_number, 1)

    def test_album_song_str_representation(self):
        album_song = AlbumSong.objects.create(
            album=self.album,
            song=self.song,
            track_number=1
        )
        expected = "Abbey Road - Come Together (трек 1)"
        self.assertEqual(str(album_song), expected)

    def test_unique_track_number_per_album(self):
        AlbumSong.objects.create(
            album=self.album,
            song=self.song,
            track_number=1
        )
        
        with self.assertRaises(IntegrityError):
            AlbumSong.objects.create(
                album=self.album,
                song=self.song,
                track_number=1
            )

    def test_same_song_different_albums(self):
        album2 = Album.objects.create(
            title="Let It Be",
            artist=self.artist,
            release_year=1970
        )
        
        AlbumSong.objects.create(
            album=self.album,
            song=self.song,
            track_number=1
        )
        AlbumSong.objects.create(
            album=album2,
            song=self.song,
            track_number=5
        )
        
        self.assertEqual(self.song.album_songs.count(), 2)

    def test_album_song_ordering(self):
        song2 = Song.objects.create(title="Something")
        
        AlbumSong.objects.create(
            album=self.album,
            song=self.song,
            track_number=2
        )
        AlbumSong.objects.create(
            album=self.album,
            song=song2,
            track_number=1
        )
        
        album_songs = AlbumSong.objects.filter(album=self.album)
        self.assertEqual(album_songs[0].track_number, 1)
        self.assertEqual(album_songs[1].track_number, 2)
