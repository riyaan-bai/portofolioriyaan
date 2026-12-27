profile = {
    "name": "Riyaan Baihaqi",
    "initials": "RB",
    "focus": "Salam kenal, saya",
    "bio": (
        "Mahasiswa Sistem Informasi yang tertarik pada project & product management, transformasi digital, perancangan & pengelolaan sistem informasi, serta pengelolaan bisnis berbasis teknologi "
    ),
    "photo": "portfolio/img/profile.png",
    "photo_alt": "Foto Saya",
    "social_links": {
        "linkedin": "https://www.linkedin.com/in/riyaan-baihaqi/",
        "github": "https://github.com/riyaan-bai",
        "instagram": "https://www.instagram.com/riyaan_baihaqi",
    },
}

# Draft content for the design review. Add dates, photos, and links after confirmation.
experiences = [
    {
        "id": "koordinator-asisten-dosen",
        "photo": "portfolio/img/experience/dokumentasi.jpg",
        "photo_alt": "Dokumentasi bersama Asisten Dosen",
        "title": "Koordinator Asisten Dosen",
        "short_desc": "Menyusun skema pembagian tugas asisten dosen, mengelola proses pembelajaran, dan mengisi asistensi perkuliahan",
        "periods": [
            {
                "duration": "Januari 2026 - Juni 2026",
                "detail": (
                    "Sebagai koordinator asisten dosen pada mata kuliah Dasar-Dasar Arsitektur Komputer, saya menyusun skema pembagian tugas asisten dosen, mengelola proses pembelajaran, mengisi asistensi, dan menyusun modul pembelajaran tambahan mengenai penggunaan tools Logisim dan AVR Assembly dalam mendalami konsep arsitektur komputer"
                ),
                "categories": ["Logisim", "Assembly", "Flip-Flop", "AVR", "Interupsi", "Register", "Memory", "Clock", "I/O"],
            },
            {
                "duration": "Agustus 2026 - Desember 2026",
                "detail": (
                    "Sebagai koordinator asisten dosen pada mata kuliah Pengantar Sistem Operasi, saya menyusun skema pembagian tugas asisten dosen, mengelola proses pembelajaran, mengisi asistensi, dan menyusun modul pembelajaran tambahan untuk mendalami pemahaman konsep virtualisasi dan bagaimana cara kerja sistem operasi dalam mengelola sumber daya komputer"
                ),
                "categories": ["Sistem Operasi", "Virtual Machine", "Paging", "Manajemen Memori", "Manajemen Proses", "Manajemen File", "Manajemen I/O", "Manajemen Jaringan"],
            },
        ],
    },
    {
        "id": "gerakan-ui-mengajar",
        "photo": "portfolio/img/experience/dokumentasi-guim.jpg",
        "photo_alt": "Dokumentasi bersama Panitia dan Pengajar Gerakan UI Mengajar",
        "title": "Gerakan Universitas Indonesia Mengajar 16",
        "short_desc": "Menyusun strategi komunikasi, mengelola media sosial, dan menyebarkan informasi kegiatan Gerakan UI Mengajar 16",
        "periods": [
            {
                "duration": "April 2026 - Sekarang",
                "detail": (
                    "Sebagai wakil kepala divisi hubungan masyarakat, saya membantu penyusunan pembagian tugas tim, menyusun strategi komunikasi, mengelola media sosial, menyebarkan informasi kegiatan, serta membangun hubungan dengan pihak internal maupun eksternal untuk mendukung keberhasilan program"
                ),
                "categories": ["Public Speaking", "Stakeholder Management", "Social Media Management", "Content Creation", "Social Media Analysis", "Communication Strategy"],
            },
        ],
    },
    {
        "id": "compfest",
        "photo": "portfolio/img/experience/dokumentasi-guim.jpg",
        "photo_alt": "Dokumentasi bersama Panitia",
        "title": "COMPFEST Fasilkom UI",
        "short_desc": "Menyusun strategi komunikasi, mengelola media sosial, dan menyebarkan informasi kegiatan COMPFEST Fasilkom UI",
        "periods": [
            {
                "duration": "April 2026 - Sekarang",
                "detail": (
                    "Sebagai wakil kepala divisi hubungan masyarakat, saya membantu penyusunan pembagian tugas tim, menyusun strategi komunikasi, mengelola media sosial, menyebarkan informasi kegiatan, serta membangun hubungan dengan pihak internal maupun eksternal untuk mendukung keberhasilan program"
                ),
                "categories": ["Public Speaking", "Stakeholder Management", "Social Media Management", "Content Creation", "Social Media Analysis", "Communication Strategy"],
            },
        ],
    },
]

projects = [
    {
        "image": "portfolio/img/projects/anafit.svg",
        "image_alt": "Ilustrasi layar daftar dan detail kelas pada aplikasi pemesanan gym",
        "title": "AnaFit",
        "description": (
            "Prototipe pemesanan kelas gym. Saya merancang tampilan daftar dan detail kelas "
            "agar jadwal, kapasitas, dan profil instruktur mudah ditemukan sebelum memesan."
        ),
        "skills": ["UI Design", "Prototyping", "draw.io"],
        "link": "",
    },
    {
        "image": "portfolio/img/projects/sikopdes.svg",
        "image_alt": "Ilustrasi alur build dan deployment aplikasi ke server",
        "title": "SIKOPDES",
        "description": (
            "Saya mengemas frontend dan backend aplikasi koperasi desa dengan Docker, "
            "lalu menyiapkan deployment ke VM AWS melalui GitLab CI/CD."
        ),
        "skills": ["Docker", "GitLab CI/CD", "AWS"],
        "link": "",
    },
    {
        "image": "portfolio/img/projects/medprima.svg",
        "image_alt": "Ilustrasi topologi jaringan yang menghubungkan tiga lokasi",
        "title": "MedPrima",
        "description": (
            "Simulasi jaringan untuk klinik, kurir, dan farmasi. Saya mengonfigurasi routing, "
            "DHCP, dan NAT, lalu menguji konektivitas antarlokasi."
        ),
        "skills": ["Packet Tracer", "Routing", "NAT"],
        "link": "",
    },
]
