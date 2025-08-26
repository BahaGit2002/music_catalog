from django.shortcuts import render
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db.models import Count
from .models import Artist, Album, Song, AlbumSong
from .serializers import (
    ArtistSerializer, ArtistDetailSerializer,
    AlbumSerializer, AlbumDetailSerializer,
    SongSerializer, AlbumSongSerializer,
)


class ArtistViewSet(viewsets.ModelViewSet):
    queryset = Artist.objects.annotate(albums_count=Count('albums'))
    serializer_class = ArtistSerializer

    def get_serializer_class(self):
        if self.action == 'retrieve':
            return ArtistDetailSerializer
        return ArtistSerializer

    @action(detail=True, methods=['get'])
    def albums(self, request, pk=None):
        artist = self.get_object()
        albums = artist.albums.all()
        serializer = AlbumSerializer(albums, many=True)
        return Response(serializer.data)


class AlbumViewSet(viewsets.ModelViewSet):
    queryset = Album.objects.select_related('artist').prefetch_related(
        'album_songs__song'
    )
    serializer_class = AlbumSerializer

    def get_serializer_class(self):
        if self.action == 'retrieve':
            return AlbumDetailSerializer
        return AlbumSerializer

    @action(detail=True, methods=['post'])
    def add_song(self, request, pk=None):
        album = self.get_object()
        song_id = request.data.get('song_id')
        track_number = request.data.get('track_number')

        if not song_id or not track_number:
            return Response(
                {'error': 'song_id и track_number обязательны'},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            song = Song.objects.get(id=song_id)
        except Song.DoesNotExist:
            return Response(
                {'error': 'Песня не найдена'},
                status=status.HTTP_404_NOT_FOUND
            )

        if AlbumSong.objects.filter(
                album=album, track_number=track_number
        ).exists():
            return Response(
                {
                    'error': f'Трек с номером {track_number} уже существует в альбоме'
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        album_song = AlbumSong.objects.create(
            album=album,
            song=song,
            track_number=track_number
        )
        serializer = AlbumSongSerializer(album_song)
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    @action(detail=True, methods=['delete'])
    def remove_song(self, request, pk=None):
        album = self.get_object()
        album_song_id = request.data.get('album_song_id')

        if not album_song_id:
            return Response(
                {'error': 'album_song_id обязателен'},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            album_song = AlbumSong.objects.get(id=album_song_id, album=album)
            album_song.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        except AlbumSong.DoesNotExist:
            return Response(
                {'error': 'Песня в альбоме не найдена'},
                status=status.HTTP_404_NOT_FOUND
            )


class SongViewSet(viewsets.ModelViewSet):
    queryset = Song.objects.annotate(albums_count=Count('album_songs'))
    serializer_class = SongSerializer

    @action(detail=True, methods=['get'])
    def albums(self, request, pk=None):
        song = self.get_object()
        album_songs = song.album_songs.select_related('album__artist').all()
        serializer = AlbumSongSerializer(album_songs, many=True)
        return Response(serializer.data)


class AlbumSongViewSet(viewsets.ModelViewSet):
    queryset = AlbumSong.objects.select_related('album', 'song')
    serializer_class = AlbumSongSerializer
