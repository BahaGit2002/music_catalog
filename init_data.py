#!/usr/bin/env python3
"""
Скрипт для инициализации тестовых данных в базе данных
"""

import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from catalog.models import Artist, Album, Song, AlbumSong


def create_sample_data():
    print("Создание тестовых данных...")

    beatles = Artist.objects.create(name="The Beatles")
    queen = Artist.objects.create(name="Queen")
    pink_floyd = Artist.objects.create(name="Pink Floyd")

    print(f"Созданы исполнители: {beatles.name}, {queen.name}, {pink_floyd.name}")

    abbey_road = Album.objects.create(
        title="Abbey Road",
        artist=beatles,
        release_year=1969
    )
    
    sgt_pepper = Album.objects.create(
        title="Sgt. Pepper's Lonely Hearts Club Band",
        artist=beatles,
        release_year=1967
    )
    
    night_at_opera = Album.objects.create(
        title="A Night at the Opera",
        artist=queen,
        release_year=1975
    )
    
    dark_side = Album.objects.create(
        title="The Dark Side of the Moon",
        artist=pink_floyd,
        release_year=1973
    )
    
    print(f"Созданы альбомы: {abbey_road.title}, {sgt_pepper.title}, {night_at_opera.title}, {dark_side.title}")
    
    come_together = Song.objects.create(title="Come Together")
    something = Song.objects.create(title="Something")
    with_little_help = Song.objects.create(title="With a Little Help from My Friends")
    lucy_in_sky = Song.objects.create(title="Lucy in the Sky with Diamonds")
    bohemian_rhapsody = Song.objects.create(title="Bohemian Rhapsody")
    time = Song.objects.create(title="Time")
    money = Song.objects.create(title="Money")
    
    print(f"Созданы песни: {come_together.title}, {something.title}, {bohemian_rhapsody.title}")
    
    AlbumSong.objects.create(album=abbey_road, song=come_together, track_number=1)
    AlbumSong.objects.create(album=abbey_road, song=something, track_number=2)
    
    AlbumSong.objects.create(album=sgt_pepper, song=with_little_help, track_number=1)
    AlbumSong.objects.create(album=sgt_pepper, song=lucy_in_sky, track_number=3)
    
    AlbumSong.objects.create(album=night_at_opera, song=bohemian_rhapsody, track_number=11)
    
    AlbumSong.objects.create(album=dark_side, song=time, track_number=4)
    AlbumSong.objects.create(album=dark_side, song=money, track_number=6)
    
    print("Тестовые данные успешно созданы!")


if __name__ == "__main__":
    create_sample_data()

