# Web UI Automation Testing - The Internet Herokuapp

Proyek portofolio **QA Automation** menggunakan **Python**, **Selenium WebDriver**, dan **Pytest** untuk menguji fitur autentikasi (*Form Authentication*) pada situs demo [The Internet Herokuapp](https://herokuapp.com).

## 🛠 Tech Stack & Tools
* **Bahasa Pemrograman:** Python 3.15.2
* **Automation Framework:** Selenium WebDriver
* **Test Runner & Reporting:** Pytest & Pytest-HTML (dengan *auto-screenshot*)
* **Test Management:** Microsoft Excel

## 📋 Test Cases
Dokumen perencanaan pengujian lengkap tersedia di [docs/test_cases_herokuapp.xlsx](docs/test_plan_herokuapp.xlsx). Ringkasan skenario yang diautomasi:

| Test Case ID | Kategori | Judul Test Case | Status |
| :--- | :--- | :--- | :---: |
| **SCN_001_TC_001** | Positif | Login berhasil menggunakan *username* dan *password* valid | ✅ PASS |
| **SCN_001_TC_002** | Positif | Logout berhasil setelah *user* masuk ke *Secure Area* | ✅ PASS |
| **SCN_001_TC_003** | Negatif | Login gagal karena *username* tidak terdaftar | ✅ PASS |
| **SCN_001_TC_004** | Negatif | Login gagal karena *password* salah | ✅ PASS |
| **SCN_001_TC_005** | Negatif | Login gagal saat kolom *username* dan *password* dikosongkan | ✅ PASS |

## 📂 Struktur Proyek
```text
herokuapp-automation/
├── docs/                   # Dokumentasi Test Plan (Excel)
├── reports/                # Laporan hasil eksekusi HTML & screenshot
├── tests/                  # Kode pengujian & konfigurasi Pytest
│   ├── conftest.py         # Setup/Teardown browser & hook auto-screenshot
│   └── test_login.py       # Skenario pengujian Form Authentication
├── .gitignore              # Daftar file/folder yang diabaikan Git
├── requirements.txt        # Daftar dependensi library Python
└── README.md               # Dokumentasi utama proyek
