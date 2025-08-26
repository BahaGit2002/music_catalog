import pytest
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from catalog.models import Artist, Album, Song, AlbumSong


@pytest.mark.django_db
class TestArtistViewSet(APITestCase):

    def setUp(self):
        self.artist = Artist.objects.create(name="The Beatles")
        self.album = Album.objects.create(
            title="Abbey Road",
            artist=self.artist,
            release_year=1969
        )

    def test_list_artists(self):
        url = reverse('artist-list')
        response = self.client.get(url)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 1)
        self.assertEqual(response.data['results'][0]['name'], "The Beatles")

    def test_create_artist(self):
        url = reverse('artist-list')
        data = {'name': 'Queen'}
        response = self.client.post(url, data, format='json')
        
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Artist.objects.count(), 2)
        self.assertEqual(response.data['name'], 'Queen')

    def test_retrieve_artist(self):
        url = reverse('artist-detail', args=[self.artist.id])
        response = self.client.get(url)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['name'], "The Beatles")
        self.assertIn('albums', response.data)

    def test_update_artist(self):
        url = reverse('artist-detail', args=[self.artist.id])
        data = {'name': 'The Beatles Updated'}
        response = self.client.put(url, data, format='json')
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['name'], 'The Beatles Updated')

    def test_delete_artist(self):
        url = reverse('artist-detail', args=[self.artist.id])
        response = self.client.delete(url)
        
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Artist.objects.count(), 0)

    def test_artist_albums_action(self):
        url = reverse('artist-albums', args=[self.artist.id])
        response = self.client.get(url)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]['title'], "Abbey Road")


@pytest.mark.django_db
class TestAlbumViewSet(APITestCase):

    def setUp(self):
        self.artist = Artist.objects.create(name="The Beatles")
        self.album = Album.objects.create(
            title="Abbey Road",
            artist=self.artist,
            release_year=1969
        )
        self.song = Song.objects.create(title="Come Together")

    def test_list_albums(self):
        url = reverse('album-list')
        response = self.client.get(url)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 1)
        self.assertEqual(response.data['results'][0]['title'], "Abbey Road")

    def test_create_album(self):
        url = reverse('album-list')
        data = {
            'title': 'Let It Be',
            'artist': self.artist.id,
            'release_year': 1970
        }
        response = self.client.post(url, data, format='json')
        
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Album.objects.count(), 2)
        self.assertEqual(response.data['title'], 'Let It Be')

    def test_retrieve_album(self):
        url = reverse('album-detail', args=[self.album.id])
        response = self.client.get(url)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['title'], "Abbey Road")
        self.assertIn('songs', response.data)

    def test_add_song_to_album(self):
        url = reverse('album-add-song', args=[self.album.id])
        data = {
            'song_id': self.song.id,
            'track_number': 1
        }
        response = self.client.post(url, data, format='json')
        
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(AlbumSong.objects.count(), 1)
        self.assertEqual(response.data['track_number'], 1)

    def test_add_song_duplicate_track_number(self):
        AlbumSong.objects.create(
            album=self.album,
            song=self.song,
            track_number=1
        )
        
        song2 = Song.objects.create(title="Something")
        url = reverse('album-add-song', args=[self.album.id])
        data = {
            'song_id': song2.id,
            'track_number': 1
        }
        response = self.client.post(url, data, format='json')
        
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)

    def test_remove_song_from_album(self):
        album_song = AlbumSong.objects.create(
            album=self.album,
            song=self.song,
            track_number=1
        )
        
        url = reverse('album-remove-song', args=[self.album.id])
        data = {'album_song_id': album_song.id}
        response = self.client.delete(url, data, format='json')
        
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(AlbumSong.objects.count(), 0)


@pytest.mark.django_db
class TestSongViewSet(APITestCase):

    def setUp(self):
        self.song = Song.objects.create(title="Come Together")
        self.artist = Artist.objects.create(name="The Beatles")
        self.album = Album.objects.create(
            title="Abbey Road",
            artist=self.artist,
            release_year=1969
        )
        self.album_song = AlbumSong.objects.create(
            album=self.album,
            song=self.song,
            track_number=1
        )

    def test_list_songs(self):
        url = reverse('song-list')
        response = self.client.get(url)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 1)
        self.assertEqual(response.data['results'][0]['title'], "Come Together")

    def test_create_song(self):
        url = reverse('song-list')
        data = {'title': 'Something'}
        response = self.client.post(url, data, format='json')
        
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Song.objects.count(), 2)
        self.assertEqual(response.data['title'], 'Something')

    def test_retrieve_song(self):
        url = reverse('song-detail', args=[self.song.id])
        response = self.client.get(url)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['title'], "Come Together")

    def test_song_albums_action(self):
        url = reverse('song-albums', args=[self.song.id])
        response = self.client.get(url)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]['track_number'], 1)


@pytest.mark.django_db
class TestAlbumSongViewSet(APITestCase):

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

    def test_list_album_songs(self):
        url = reverse('albumsong-list')
        response = self.client.get(url)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 1)
        self.assertEqual(response.data['results'][0]['track_number'], 1)

    def test_create_album_song(self):
        song2 = Song.objects.create(title="Something")
        url = reverse('albumsong-list')
        data = {
            'album': self.album.id,
            'song': song2.id,
            'track_number': 2
        }
        response = self.client.post(url, data, format='json')
        
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(AlbumSong.objects.count(), 2)
        self.assertEqual(response.data['track_number'], 2)

    def test_create_album_song_missing_fields(self):
        url = reverse('albumsong-list')
        data = {'song': self.song.id, 'track_number': 2}
        response = self.client.post(url, data, format='json')
        
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('album', response.data)

    def test_retrieve_album_song(self):
        url = reverse('albumsong-detail', args=[self.album_song.id])
        response = self.client.get(url)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['track_number'], 1)
        self.assertEqual(response.data['album_title'], "Abbey Road")
        self.assertEqual(response.data['song_title'], "Come Together")

    def test_update_album_song(self):
        url = reverse('albumsong-detail', args=[self.album_song.id])
        data = {
            'album': self.album.id,
            'song': self.song.id,
            'track_number': 5
        }
        response = self.client.put(url, data, format='json')
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['track_number'], 5)

    def test_delete_album_song(self):
        url = reverse('albumsong-detail', args=[self.album_song.id])
        response = self.client.delete(url)
        
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(AlbumSong.objects.count(), 0)


@pytest.mark.django_db
class TestAPIEndpoints(APITestCase):

    def setUp(self):
        self.artist = Artist.objects.create(name="The Beatles")
        self.album = Album.objects.create(
            title="Abbey Road",
            artist=self.artist,
            release_year=1969
        )
        self.song = Song.objects.create(title="Come Together")

    def test_complete_workflow(self):
        song_url = reverse('song-list')
        song_data = {'title': 'Something'}
        response = self.client.post(song_url, song_data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        song_id = response.data['id']

        add_song_url = reverse('album-add-song', args=[self.album.id])
        add_song_data = {
            'song_id': song_id,
            'track_number': 2
        }
        response = self.client.post(add_song_url, add_song_data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

        album_url = reverse('album-detail', args=[self.album.id])
        response = self.client.get(album_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['songs']), 1)
        self.assertEqual(response.data['songs'][0]['track_number'], 2)

        song_albums_url = reverse('song-albums', args=[song_id])
        response = self.client.get(song_albums_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]['track_number'], 2)
