# Praktikum Minggu MODUL 11 - Sistem Terdesentralisasi, Blockchain dan Web 3.0


| | |
| --- | --- |
| **Mata Kuliah** | Praktikum Sistem Terdistribusi dan Terdesentralisasi | 
| **Topik** | Sistem Terdesentralisasi, Blockchain dan Web 3.0 |
| **Nama** | Yesaya Mexi Dasalaku |
| **NIM** | 255410029 | 
| **Kelas** | IF-1 |

---

#  TUJUAN PRAKTIKUM

---
#  DASAR TEORI

---
#  PEMBAHASAN PRAKTIKUM
## Langkah dan Pembahasan Praktikum

### Gambar 1 — Pengecekan Versi Python

Langkah awal adalah memastikan Python sudah terpasang dengan menjalankan perintah `python --version` di Command Prompt. Hasilnya menunjukkan **Python 3.13.0**, sehingga lingkungan pemrograman dinyatakan siap dipakai untuk praktikum.

![Pengecekan versi Python](images/gambar_01.png)

### Gambar 2 — Percobaan Hash SHA-256 dengan hashlib

Modul `hashlib` digunakan untuk menghitung SHA-256 dari teks "UTDI" dan "Fakultas Teknologi Informasi". Kedua teks menghasilkan hash yang sama sekali berbeda. Ini membuktikan sifat fungsi hash: input yang sama selalu memberi hasil yang sama, sedangkan perubahan sekecil apa pun pada input mengubah hash secara total. Tampilan ini memakai Python 3.15.0 melalui perintah `py`, berbeda dari versi pada Gambar 1.

![Percobaan hash SHA-256 dengan hashlib](images/gambar_02.png)

### Gambar 3 — Kelas CoreBlockchain (Struktur Satu Blok)

Kelas ini mewakili satu blok dengan atribut indeks, timestamp, data, hash sebelumnya, dan nonce. Method `count_hash` menggabungkan seluruh atribut tersebut menjadi satu string, lalu menghitung SHA-256-nya sebagai hash blok.

![Kelas CoreBlockchain](images/gambar_03.png)

### Gambar 4 — Kelas UtdiBlockchain (Pengelola Rantai)

Kelas ini mengelola rantai blok. Saat dibuat, rantai langsung diisi blok genesis dengan hash sebelumnya `"0"`. Method `add_block` membuat blok baru yang hash sebelumnya diambil dari hash blok terakhir, sehingga setiap blok terhubung ke blok sebelumnya.

![Kelas UtdiBlockchain](images/gambar_04.png)

### Gambar 5 — Program Demo Penggunaan Blockchain

Program demo membuat objek `UtdiBlockchain`, menambahkan dua transaksi (Bambang ke Zaky 5 koin dan Zaky ke Didik 10 koin), lalu mencetak indeks, data, hash sebelumnya, dan hash sekarang dari setiap blok.

![Program demo penggunaan blockchain](images/gambar_05.png)

### Gambar 6 — Struktur File Proyek

Folder `src` berisi empat file: `blockchain_demo_01.py` (demo), `CoreBlockchain.py` (blok), `hash_demo.py` (percobaan hash), dan `UtdiBlockchain.py` (pengelola rantai). Pemisahan ini memudahkan pengelolaan kode.

![Struktur file proyek](images/gambar_06.png)

### Gambar 7 — Hasil Eksekusi blockchain_demo_01.py

Program menghasilkan Blok #0 (genesis), #1, dan #2. Hash sebelumnya pada tiap blok sama dengan hash sekarang pada blok sebelumnya, dan itulah yang menautkan blok menjadi rantai. Jika data satu blok diubah, hash-nya berubah dan tautan ke blok berikutnya menjadi tidak valid. Pada bagian bawah terlihat perintah untuk membuka halaman unduh MetaMask dan faucet Chainlink.

![Hasil eksekusi blockchain_demo_01.py](images/gambar_07.png)

### Gambar 8 — Halaman Unduh MetaMask

MetaMask adalah dompet kripto berbentuk ekstensi browser. Halaman unduhnya menyediakan pilihan untuk Chrome, Firefox, Brave, Opera, dan Edge.

![Halaman unduh MetaMask](images/gambar_08.png)

### Gambar 9 — Menambahkan MetaMask ke Microsoft Edge

Edge menampilkan konfirmasi penambahan ekstensi beserta izin yang diminta, yaitu membaca dan mengubah data di semua situs serta menampilkan notifikasi. Pilih **Add extension** untuk melanjutkan.

![Menambahkan MetaMask ke Microsoft Edge](images/gambar_09.png)

### Gambar 10 — MetaMask Berhasil Terpasang

Muncul notifikasi bahwa MetaMask telah terpasang. Halaman awal menawarkan **Create a new wallet** untuk membuat dompet baru atau **I have an existing wallet** untuk memakai dompet yang sudah ada.

![MetaMask berhasil terpasang](images/gambar_10.png)

### Gambar 11 — Membuat Password Dompet

Password dibuat dan dikonfirmasi (minimal 8 karakter). Password ini tidak dapat direset oleh MetaMask, sehingga kehilangannya berarti kehilangan akses ke dompet di perangkat tersebut. Password harus disimpan dengan aman.

![Membuat password dompet](images/gambar_11.png)

### Gambar 12 — Dompet Siap Digunakan

Layar "Your wallet is ready!" menandakan proses pembuatan dompet selesai. Dompet dapat dibuka dengan tombol **Open wallet**.

![Dompet siap digunakan](images/gambar_12.png)

### Gambar 13 — Beranda Dompet MetaMask

Beranda menampilkan Account 1 dengan alamat dompet yang diawali `0x499de` dan berakhir `206a0`. Saldo masih kosong, sehingga muncul ajakan **Fund your wallet**. Tersedia menu Buy, Swap, Send, dan Receive.

![Beranda dompet MetaMask](images/gambar_13.png)

### Gambar 14 — Daftar Token Awal

Daftar token (Bitcoin, Ethereum, BNB, POL, dan lainnya) menunjukkan saldo $0, karena dompet baru dan belum menerima dana.

![Daftar token awal](images/gambar_14.png)

### Gambar 15 — Mengaktifkan Jaringan Uji (Testnet)

Di pengaturan jaringan, opsi **Show test networks** diaktifkan sehingga jaringan uji seperti Sepolia dan Linea Sepolia muncul. Testnet dipakai agar praktik tidak memakai uang asli.

![Mengaktifkan jaringan uji (testnet)](images/gambar_15.png)

### Gambar 16 — Alamat Dompet pada Berbagai Jaringan

Satu akun menyediakan alamat untuk beberapa jaringan: Ethereum, Bitcoin, Solana, Tron, dan Stellar. Untuk praktikum ini dipakai alamat Ethereum.

![Alamat dompet pada berbagai jaringan](images/gambar_16.png)

### Gambar 17 — Berpindah ke Jaringan Sepolia

Jaringan aktif diubah menjadi Sepolia. Saldo tercatat 0 SepoliaETH, sehingga dompet perlu diisi token uji lewat faucet.

![Berpindah ke jaringan Sepolia](images/gambar_17.png)

### Gambar 18 — Memilih Faucet Ethereum Sepolia

Pada situs Chainlink Faucets dipilih Ethereum Sepolia, yang membagikan 0,5 ETH testnet. Tombol **Continue** digunakan untuk lanjut.

![Memilih faucet Ethereum Sepolia](images/gambar_18.png)

### Gambar 19 — Memasukkan Alamat Dompet

Pada jendela **Connect your wallet**, alamat dompet Ethereum dimasukkan ke kolom yang tersedia. Terdapat catatan bahwa permintaan token native memerlukan 1 LINK di Ethereum Mainnet, tetapi aturan itu tidak berlaku untuk testnet LINK.

![Memasukkan alamat dompet](images/gambar_19.png)

### Gambar 20 — Pilihan Dompet yang Dapat Dihubungkan

Tersedia pilihan MetaMask, Coinbase Wallet, WalletConnect, Rabby Wallet, dan Phantom. Pilihan masih redup karena persetujuan Terms of Service belum dicentang.

![Pilihan dompet yang dapat dihubungkan](images/gambar_20.png)

### Gambar 21 — Menyetujui Terms of Service dan Memilih MetaMask

Kotak persetujuan Chainlink Foundation Terms of Service dicentang sehingga pilihan dompet aktif, lalu MetaMask dipilih.

![Menyetujui Terms of Service dan memilih MetaMask](images/gambar_21.png)

### Gambar 22 — Memberi Izin Koneksi pada MetaMask

MetaMask meminta persetujuan menghubungkan faucets.chain.link dengan Account 1. Situs hanya dapat melihat alamat, saldo, dan aktivitas serta mengirim permintaan transaksi, dan tidak dapat memindahkan dana tanpa izin pengguna.

![Memberi izin koneksi pada MetaMask](images/gambar_22.png)

### Gambar 23 — Koneksi Berhasil

Faucets.chain.link tampil sebagai situs yang terhubung di MetaMask. Jaringan masih Sepolia dan saldo masih 0 SepoliaETH karena token belum diminta.

![Koneksi berhasil](images/gambar_23.png)

### Gambar 24 — Konfirmasi Permintaan Token

Halaman **Get tokens** menampilkan Ethereum Sepolia (0,5 ETH) dengan alamat penerima. Setelah dikonfirmasi lewat tombol **Get tokens**, faucet mengirim ETH uji ke dompet.

![Konfirmasi permintaan token](images/gambar_24.png)



# TUGAS


---
# KESIMPULAN


---
# REFERENSI






