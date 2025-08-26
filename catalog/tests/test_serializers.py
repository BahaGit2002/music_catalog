import pytest
from django.test import TestCase
from rest_framework.exceptions import ValidationError
from catalog.models import Artist, Album, Song, AlbumSong
from catalog.serializers import (
    ArtistSerializer, AlbumSerializer, SongSerializer, 
    AlbumSongSerializer, ArtistDetailSerializer, AlbumDetailSerializer
)


@pytest.mark.django_db
class TestArtistSerializer(TestCase):

    def setUp(self):
        self.artist = Artist.objects.create(name="The Beatles")
        self.album = Album.objects.create(
            title="Abbey Road",
            artist=self.artist,
            release_year=1969
        )

    def test_artist_serializer_fields(self):
        serializer = ArtistSerializer(self.artist)
        data = serializer.data
        
        self.assertIn('id', data)
        self.assertIn('name', data)
        self.assertIn('albums_count', data)
        self.assertIn('created_at', data)
        self.assertIn('updated_at', data)
        
        self.assertEqual(data['name'], "The Beatles")
        self.assertEqual(data['albums_count'], 1)

    def test_artist_serializer_create(self):
        data = {'name': 'Queen'}
        serializer = ArtistSerializer(data=data)
        
        self.assertTrue(serializer.is_valid())
        artist = serializer.save()
        
        self.assertEqual(artist.name, 'Queen')
        self.assertEqual(Artist.objects.count(), 2)

    def test_artist_serializer_update(self):
        data = {'name': 'The Beatles Updated'}
        serializer = ArtistSerializer(self.artist, data=data)
        
        self.assertTrue(serializer.is_valid())
        artist = serializer.save()
        
        self.assertEqual(artist.name, 'The Beatles Updated')

    def test_artist_serializer_validation(self):
        data = {'name': ''}
        serializer = ArtistSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('name', serializer.errors)

        data = {}
        serializer = ArtistSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('name', serializer.errors)


@pytest.mark.django_db
class TestAlbumSerializer(TestCase):

    def setUp(self):
        self.artist = Artist.objects.create(name="The Beatles")
        self.album = Album.objects.create(
            title="Abbey Road",
            artist=self.artist,
            release_year=1969
        )

    def test_album_serializer_fields(self):
        serializer = AlbumSerializer(self.album)
        data = serializer.data
        
        self.assertIn('id', data)
        self.assertIn('title', data)
        self.assertIn('artist', data)
        self.assertIn('artist_name', data)
        self.assertIn('release_year', data)
        self.assertIn('songs_count', data)
        self.assertIn('songs', data)
        
        self.assertEqual(data['title'], "Abbey Road")
        self.assertEqual(data['artist_name'], "The Beatles")
        self.assertEqual(data['release_year'], 1969)
        self.assertEqual(data['songs_count'], 0)

    def test_album_serializer_create(self):
        data = {
            'title': 'Let It Be',
            'artist': self.artist.id,
            'release_year': 1970
        }
        serializer = AlbumSerializer(data=data)
        
        self.assertTrue(serializer.is_valid())
        album = serializer.save()
        
        self.assertEqual(album.title, 'Let It Be')
        self.assertEqual(album.artist, self.artist)
        self.assertEqual(album.release_year, 1970)

    def test_album_serializer_with_songs(self):
        song = Song.objects.create(title="Come Together")
        AlbumSong.objects.create(
            album=self.album,
            song=song,
            track_number=1
        )
        
        serializer = AlbumSerializer(self.album)
        data = serializer.data
        
        self.assertEqual(data['songs_count'], 1)
        self.assertEqual(len(data['songs']), 1)
        self.assertEqual(data['songs'][0]['track_number'], 1)


@pytest.mark.django_db
class TestSongSerializer(TestCase):

    def setUp(self):
        self.song = Song.objects.create(title="Come Together")

    def test_song_serializer_fields(self):
        serializer = SongSerializer(self.song)
        data = serializer.data
        
        self.assertIn('id', data)
        self.assertIn('title', data)
        self.assertIn('albums_count', data)
        self.assertIn('created_at', data)
        self.assertIn('updated_at', data)
        
        self.assertEqual(data['title'], "Come Together")
        self.assertEqual(data['albums_count'], 0)

    def test_song_serializer_create(self):
        data = {'title': 'Something'}
        serializer = SongSerializer(data=data)
        
        self.assertTrue(serializer.is_valid())
        song = serializer.save()
        
        self.assertEqual(song.title, 'Something')

    def test_song_serializer_with_albums(self):
        artist = Artist.objects.create(name="The Beatles")
        album = Album.objects.create(
            title="Abbey Road",
            artist=artist,
            release_year=1969
        )
        AlbumSong.objects.create(
            album=album,
            song=self.song,
            track_number=1
        )
        
        serializer = SongSerializer(self.song)
        data = serializer.data
        
        self.assertEqual(data['albums_count'], 1)


@pytest.mark.django_db
class TestAlbumSongSerializer(TestCase):

    def setUp(self):
        self.artist = Artist.objects.create(name="The Beatles")
        self.album = Album.objects.create(
            title="Abbey Road",
            artist=self.artist,
            release_year=1969
        )
        self.song = Song.objects.create(title="Come Together")
        self.album_song = AlbumSong.objects.create(
            album=self.album,
            song=self.song,
            track_number=1
        )

    def test_album_song_serializer_fields(self):
        serializer = AlbumSongSerializer(self.album_song)
        data = serializer.data
        
        self.assertIn('id', data)
        self.assertIn('album', data)
        self.assertIn('album_title', data)
        self.assertIn('song', data)
        self.assertIn('song_title', data)
        self.assertIn('track_number', data)
        
        self.assertEqual(data['album'], self.album.id)
        self.assertEqual(data['album_title'], "Abbey Road")
        self.assertEqual(data['song'], self.song.id)
        self.assertEqual(data['song_title'], "Come Together")
        self.assertEqual(data['track_number'], 1)

    def test_album_song_serializer_create(self):
        song2 = Song.objects.create(title="Something")
        data = {
            'album': self.album.id,
            'song': song2.id,
            'track_number': 2
        }
        serializer = AlbumSongSerializer(data=data)
        
        self.assertTrue(serializer.is_valid())
        album_song = serializer.save()
        
        self.assertEqual(album_song.album, self.album)
        self.assertEqual(album_song.song, song2)
        self.assertEqual(album_song.track_number, 2)

    def test_album_song_serializer_validation_missing_fields(self):
        data = {'song': self.song.id, 'track_number': 1}
        serializer = AlbumSongSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('album', serializer.errors)

        data = {'album': self.album.id, 'track_number': 1}
        serializer = AlbumSongSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('song', serializer.errors)

        data = {'album': self.album.id, 'song': self.song.id}
        serializer = AlbumSongSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('track_number', serializer.errors)

    def test_album_song_serializer_validation_duplicate_track(self):
        song2 = Song.objects.create(title="Something")
        data = {
            'album': self.album.id,
            'song': song2.id,
            'track_number': 1
        }
        serializer = AlbumSongSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('non_field_errors', serializer.errors)


@pytest.mark.django_db
class TestDetailSerializers(TestCase):

    def setUp(self):
        self.artist = Artist.objects.create(name="The Beatles")
        self.album = Album.objects.create(
            title="Abbey Road",
            artist=self.artist,
            release_year=1969
        )
        self.song = Song.objects.create(title="Come Together")
        self.album_song = AlbumSong.objects.create(
            album=self.album,
            song=self.song,
            track_number=1
        )

    def test_artist_detail_serializer(self):
        serializer = ArtistDetailSerializer(self.artist)
        data = serializer.data
        
        self.assertIn('albums', data)
        self.assertEqual(len(data['albums']), 1)
        self.assertEqual(data['albums'][0]['title'], "Abbey Road")

    def test_album_detail_serializer(self):
        serializer = AlbumDetailSerializer(self.album)
        data = serializer.data
        
        self.assertIn('artist', data)
        self.assertIn('songs', data)
        self.assertEqual(data['artist']['name'], "The Beatles")
        self.assertEqual(len(data['songs']), 1)
        self.assertEqual(data['songs'][0]['track_number'], 1)
