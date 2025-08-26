from django.db import models


class Artist(models.Model):
    name = models.CharField(max_length=200, verbose_name="Название")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Исполнитель"
        verbose_name_plural = "Исполнители"
        ordering = ['name']

    def __str__(self):
        return self.name


class Album(models.Model):
    title = models.CharField(max_length=200, verbose_name="Название")
    artist = models.ForeignKey(
        Artist,
        on_delete=models.CASCADE,
        related_name='albums',
        verbose_name="Исполнитель"
    )
    release_year = models.PositiveIntegerField(verbose_name="Год выпуска")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Альбом"
        verbose_name_plural = "Альбомы"
        ordering = ['-release_year', 'title']
        unique_together = ['title', 'artist', 'release_year']

    def __str__(self):
        return f"{self.title} - {self.artist.name} ({self.release_year})"


class Song(models.Model):
    title = models.CharField(max_length=200, verbose_name="Название")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Песня"
        verbose_name_plural = "Песни"
        ordering = ['title']

    def __str__(self):
        return self.title


class AlbumSong(models.Model):
    album = models.ForeignKey(
        Album,
        on_delete=models.CASCADE,
        related_name='album_songs',
        verbose_name="Альбом"
    )
    song = models.ForeignKey(
        Song,
        on_delete=models.CASCADE,
        related_name='album_songs',
        verbose_name="Песня"
    )
    track_number = models.PositiveIntegerField(
        verbose_name="Порядковый номер в альбоме"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Песня в альбоме"
        verbose_name_plural = "Песни в альбомах"
        ordering = ['album', 'track_number']
        unique_together = ['album', 'track_number']

    def __str__(self):
        return f"{self.album.title} - {self.song.title} (трек {self.track_number})"
