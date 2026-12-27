# Portofolio Riyaan Baihaqi

Portofolio satu halaman dengan template Django, Tailwind CSS, dan JavaScript. Konten disimpan sebagai data statis dan bisa diperbarui langsung di repositori.

## Menjalankan di Windows

Siapkan Python 3.12 atau yang lebih baru, Node.js 22 atau yang lebih baru, serta npm.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
if (-not (Test-Path -LiteralPath .env)) { Copy-Item .env.example .env }
.\.venv\Scripts\python.exe manage.py tailwind install
.\.venv\Scripts\python.exe manage.py tailwind build
.\.venv\Scripts\python.exe manage.py runserver
```

Buka [http://127.0.0.1:8000/](http://127.0.0.1:8000/). Jika perintah `python` mengarah ke alias Microsoft Store, gunakan path lengkap interpreter Python saat membuat `.venv`. Di macOS dan Linux, gunakan `.venv/bin/python` dan salin `.env.example` ke `.env` jika belum ada.

Untuk mengompilasi ulang CSS setiap kali template atau stylesheet berubah, jalankan `manage.py tailwind start` dengan interpreter virtual environment di terminal terpisah.

## Mengubah konten

- Data profil, tautan sosial, pengalaman, dan proyek berada di `apps/portfolio/data.py`.
- Untuk mengganti monogram dengan foto, simpan gambar di `apps/portfolio/static/portfolio/img/`, lalu isi `profile["photo"]` dengan path seperti `portfolio/img/profil.webp` dan isi `profile["photo_alt"]`.
- Isi `duration` untuk tanggal pengalaman, `social_links` untuk URL profil, dan `link` untuk URL proyek. Tautan ditampilkan setelah URL diisi. Tambahkan teks `alt` ketika mengganti gambar pengalaman atau proyek.
- Jika satu jabatan mencakup beberapa periode, tambahkan entri ke daftar `periods` pada jabatan tersebut. Isi `duration`, `detail`, dan `categories` untuk setiap periode. Blok ditampilkan dari atas ke bawah sesuai urutan dalam daftar, seperti detail **Koordinator Asisten Dosen**.
- Template utama berada di `apps/portfolio/templates/portfolio/`.
- Token warna berada di `apps/portfolio/static/portfolio/css/input.css`. Entry point build CSS berada di `theme/static_src/input.css`.

Font IBM Plex disimpan bersama aset aplikasi. Ikon merek sosial berasal dari [Bootstrap Icons](https://icons.getbootstrap.com/) dan disertakan sebagai SVG.

## Navigasi pengalaman

Carousel berganti otomatis setiap 5 detik. Setelah navigasi manual, carousel menunggu setidaknya 8 detik sebelum berganti. Putaran ditahan selama panel detail terbuka, penunjuk berada di atas slide, atau fokus keyboard berada di kontrol navigasi atau panel. Pengunjung bisa menjeda putaran dengan tombol **Jeda otomatis**. Preferensi reduced motion membuat putaran otomatis mulai dalam keadaan nonaktif.

Dengan keyboard, gunakan `Tab` untuk berpindah kontrol dan `Enter` atau `Space` untuk membukanya. Tombol panah kiri dan kanan juga berfungsi saat kontrol navigasi carousel mendapat fokus.

## Pengaturan Django

`manage.py` menggunakan `config.settings.development` secara default. Entry point WSGI dan ASGI menggunakan `config.settings.production`. Untuk menjalankan konfigurasi production, tentukan `DJANGO_SECRET_KEY` dan `DJANGO_ALLOWED_HOSTS` melalui environment atau `.env`.

Konfigurasi ekspor statis dan Netlify akan ditambahkan pada tahap build dan deployment.
