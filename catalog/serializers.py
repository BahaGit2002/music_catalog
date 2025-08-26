from rest_framework import serializers
from .models import Artist, Album, Song, AlbumSong


class ArtistSerializer(serializers.ModelSerializer):
    albums_count = serializers.SerializerMethodField()

    class Meta:
        model = Artist
        fields = ['id', 'name', 'albums_count', 'created_at', 'updated_at']
        read_only_fields = ['created_at', 'updated_at']

    def get_albums_count(self, obj):
        return obj.albums.count()


class SongSerializer(serializers.ModelSerializer):
    albums_count = serializers.SerializerMethodField()

    class Meta:
        model = Song
        fields = ['id', 'title', 'albums_count', 'created_at', 'updated_at']
        read_only_fields = ['created_at', 'updated_at']

    def get_albums_count(self, obj):
        return obj.album_songs.count()


class AlbumSongSerializer(serializers.ModelSerializer):
    song_title = serializers.CharField(source='song.title', read_only=True)
    album_title = serializers.CharField(source='album.title', read_only=True)

    class Meta:
        model = AlbumSong
        fields = ['id', 'album', 'album_title', 'song', 'song_title',
                  'track_number', 'created_at', 'updated_at']
        read_only_fields = ['created_at', 'updated_at']

    def validate(self, data):
        album = data.get('album')
        song = data.get('song')
        track_number = data.get('track_number')

        if not album:
            raise serializers.ValidationError(
                "Поле 'album' обязательно для заполнения"
            )
        if not song:
            raise serializers.ValidationError(
                "Поле 'song' обязательно для заполнения"
            )
        if not track_number:
            raise serializers.ValidationError(
                "Поле 'track_number' обязательно для заполнения"
            )

        if AlbumSong.objects.filter(
                album=album, track_number=track_number
        ).exists():
            raise serializers.ValidationError(
                f"Трек с номером {track_number} уже существует в альбоме"
            )

        return data


class AlbumSerializer(serializers.ModelSerializer):
    artist_name = serializers.CharField(source='artist.name', read_only=True)
    songs_count = serializers.SerializerMethodField()
    songs = AlbumSongSerializer(
        source='album_songs', many=True, read_only=True
    )

    class Meta:
        model = Album
        fields = [
            'id', 'title', 'artist', 'artist_name', 'release_year',
            'songs_count', 'songs', 'created_at', 'updated_at'
        ]
        read_only_fields = ['created_at', 'updated_at']

    def get_songs_count(self, obj):
        return obj.album_songs.count()


class AlbumDetailSerializer(serializers.ModelSerializer):
    artist = ArtistSerializer(read_only=True)
    songs = AlbumSongSerializer(
        source='album_songs', many=True, read_only=True
    )

    class Meta:
        model = Album
        fields = [
            'id', 'title', 'artist', 'release_year',
            'songs', 'created_at', 'updated_at'
        ]
        read_only_fields = ['created_at', 'updated_at']


class ArtistDetailSerializer(serializers.ModelSerializer):
    albums = AlbumSerializer(many=True, read_only=True)

    class Meta:
        model = Artist
        fields = ['id', 'name', 'albums', 'created_at', 'updated_at']
        read_only_fields = ['created_at', 'updated_at']
