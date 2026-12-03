# 🎵 Spotify Şarkı Yöneticisi (Python + SQLite3)

Şarkıları bir **SQLite** veritabanında saklayan, terminalden kullanılan küçük bir müzik kütüphanesi uygulaması.

## Özellikler

| Seçenek | Ne yapar? |
|---|---|
| 1 | Kayıtlı tüm şarkıları listeler |
| 2 | İsmine göre şarkı arar |
| 3 | Yeni şarkı ekler (ad, sanatçı, tür, süre) |
| 4 | Şarkı siler |
| 5 | Tüm şarkıların toplam süresini gösterir |
| q | Programdan çıkar |

## Proje yapısı

```
Spotify/
├── Spotify.py         # MySong ve Spotify sınıfları (veritabanı işlemleri)
├── proje_testing.py   # Terminal menüsü, programı buradan başlatırsın
└── Spotify.db         # SQLite veritabanı dosyası
```

- **`MySong` sınıfı:** Bir şarkıyı temsil eder (ad, sanatçı, tür, süre).
- **`Spotify` sınıfı:** Veritabanına bağlanır, `songs` tablosu yoksa oluşturur. Ekleme, silme, arama ve listeleme işlemlerini yapar.

## Öğrendiklerim

- Python'da sınıf (class) yapısı ve `__str__` metodu
- `sqlite3` modülü ile tablo oluşturma ve `INSERT`, `SELECT`, `DELETE`, `SUM` sorguları
- SQL injection'a karşı `?` yer tutucularıyla parametreli sorgu yazmak

## Çalıştırma

Python 3 yeterli, ek kütüphane gerekmez (`sqlite3` Python ile birlikte gelir).

```bash
cd Spotify
python proje_testing.py
```
