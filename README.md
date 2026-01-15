\# Resmi ve Dini Tatiller Projesi



Bu proje, Türkiye'deki resmi ve dini tatilleri Python kullanarak bir web sitesinden çekmek,

bu verileri listelemek ve PostgreSQL veritabanında saklamak amacıyla geliştirilmiştir.



\## Projenin Amacı

\- Web üzerinden tatil verilerini çekmek

\- Tatil bilgilerini işleyerek belirli bir yıla göre filtrelemek

\- Verileri PostgreSQL veritabanında kalıcı olarak saklamak

\- Tatilleri tarih sırasına göre listelemek



\## Kullanılan Teknolojiler

\- Python

\- PostgreSQL

\- requests

\- ics

\- psycopg2

\- GitHub



\## Proje Dosyaları

\- `holidays\_api.py` : Tatil verilerinin web sitesinden çekilmesi ve kontrol edilmesi

\- `db\_test.py` : PostgreSQL bağlantısı kurulması ve tatil verilerinin veritabanına kaydedilmesi



\## Açıklama

Projede kullanılan veri kaynağından gelen İngilizce resmi tatiller,

manuel eşleştirme yöntemiyle Türkçeye çevrilmiştir.

Dini tatiller ise kaynakta Türkçe olarak geldiği için olduğu gibi kullanılmıştır.



Bu proje, staj sürecinde Python ve veritabanı kullanımı öğrenmek amacıyla geliştirilmiştir.



