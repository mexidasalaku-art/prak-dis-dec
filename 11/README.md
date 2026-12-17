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
# Laporan Praktikum Blockchain Sederhana dengan Python

**Nama:** Yesaya Mexi Dasalaku
**NIM:** 255410029
**Kelas:** IF-1
**Program Studi:** Informatika
**Universitas:** Universitas Teknologi Digital Indonesia (UTDI)
**Tanggal:** 17 Desember 2026

---

## Daftar Isi

- [Pendahuluan](#pendahuluan)
- [Tujuan Praktikum](#tujuan-praktikum)
- [Dasar Teori](#dasar-teori)
- [Alat dan Bahan](#alat-dan-bahan)
- [Langkah Praktikum](#langkah-praktikum)
- [Pembahasan](#pembahasan)
- [Kesimpulan](#kesimpulan)

---

## Pendahuluan

Blockchain adalah rantai blok data yang saling terhubung melalui nilai hash. Setiap blok menyimpan tiga komponen utama: data transaksi, hash blok sebelumnya, dan hash miliknya sendiri. Karena setiap blok mereferensikan hash blok di depannya, perubahan sekecil apa pun pada satu blok akan mengubah hash-nya dan memutus keterkaitan dengan blok berikutnya. Sifat inilah yang membuat blockchain sulit dimanipulasi [1].

Pada praktikum ini dibangun sebuah blockchain sederhana menggunakan Python, kemudian dipasang dompet kripto MetaMask dan dihubungkan ke faucet Chainlink untuk meminta token uji pada jaringan Sepolia. Seluruh proses dilakukan pada testnet sehingga tidak melibatkan dana asli [1].

---

## Tujuan Praktikum

1. Memahami cara kerja fungsi hash SHA-256.
2. Membuat struktur blok dan rantai blok menggunakan Python.
3. Mengenal proses pemasangan dan penggunaan dompet MetaMask.
4. Menghubungkan dompet ke faucet testnet untuk memperoleh token uji.

---

## Dasar Teori

### Fungsi Hash SHA-256

SHA-256 adalah fungsi hash kriptografis yang mengubah input berapa pun panjangnya menjadi keluaran tetap sepanjang 256 bit (64 karakter heksadesimal). Fungsi ini memiliki dua sifat penting:

- **Deterministik** — input yang sama selalu menghasilkan hash yang sama.
- **Efek avalanche** — perubahan sekecil apa pun pada input mengubah hash secara total.

Kedua sifat ini membuat SHA-256 ideal untuk menjaga integritas data pada blockchain.

### Struktur Blok

| Komponen | Keterangan |
|----------|------------|
| `index` | Nomor urut blok dalam rantai |
| `timestamp` | Waktu pembuatan blok |
| `data` | Informasi/transaksi yang disimpan |
| `previous_hash` | Hash dari blok sebelumnya |
| `nonce` | Nilai yang dapat diubah untuk proses penambangan |
| `hash` | Hash dari blok itu sendiri |

### Testnet dan Faucet

Testnet adalah jaringan blockchain tiruan yang menggunakan token tanpa nilai nyata, digunakan khusus untuk pengujian. Faucet adalah layanan yang membagikan token testnet secara gratis agar pengembang dapat mencoba aplikasi tanpa mengeluarkan biaya [1].

---

## Alat dan Bahan

- Python 3.13.0
- Modul bawaan `hashlib`
- Browser Microsoft Edge
- Ekstensi MetaMask
- Chainlink Faucet (Ethereum Sepolia)

---

## Langkah Praktikum

### 1. Persiapan Lingkungan Python

Memastikan Python sudah terpasang dengan menjalankan perintah berikut di Command Prompt:

```bash
python --version
```

Hasilnya menunjukkan **Python 3.13.0**, sehingga lingkungan pemrograman siap digunakan [1].

### 2. Percobaan Hash SHA-256

Modul `hashlib` digunakan untuk menghitung SHA-256 dari dua teks berbeda:

```python
import hashlib

teks1 = "UTDI"
teks2 = "Fakultas Teknologi Informasi"

hash1 = hashlib.sha256(teks1.encode()).hexdigest()
hash2 = hashlib.sha256(teks2.encode()).hexdigest()

print("Hash UTDI :", hash1)
print("Hash FTI  :", hash2)
```

Kedua teks menghasilkan hash yang sama sekali berbeda. Ini membuktikan bahwa perubahan sekecil apa pun pada input mengubah hash secara total [1].

### 3. Membuat Kelas Blok (`CoreBlockchain.py`)

Kelas ini merepresentasikan satu blok. Method `count_hash` menggabungkan seluruh atribut menjadi satu string, lalu menghitung SHA-256-nya:

```python
import hashlib
import time

class CoreBlockchain:
    def __init__(self, index, data, previous_hash, nonce=0):
        self.index = index
        self.timestamp = time.time()
        self.data = data
        self.previous_hash = previous_hash
        self.nonce = nonce
        self.hash = self.count_hash()

    def count_hash(self):
        isi = f"{self.index}{self.timestamp}{self.data}{self.previous_hash}{self.nonce}"
        return hashlib.sha256(isi.encode()).hexdigest()
```

### 4. Membuat Pengelola Rantai (`UtdiBlockchain.py`)

Kelas ini mengelola kumpulan blok. Saat objek dibuat, rantai langsung diisi blok genesis dengan `previous_hash` bernilai `"0"`. Method `add_block` membuat blok baru yang hash sebelumnya diambil dari hash blok terakhir:

```python
class UtdiBlockchain:
    def __init__(self):
        self.chain = [CoreBlockchain(0, "Genesis Block", "0")]

    def add_block(self, data):
        blok_terakhir = self.chain[-1]
        blok_baru = CoreBlockchain(
            index=len(self.chain),
            data=data,
            previous_hash=blok_terakhir.hash
        )
        self.chain.append(blok_baru)

    def tampilkan_chain(self):
        for blok in self.chain:
            print(f"Blok #{blok.index}")
            print(f"  Data          : {blok.data}")
            print(f"  Previous Hash : {blok.previous_hash}")
            print(f"  Hash          : {blok.hash}")
            print()
```

### 5. Menjalankan Program Demo (`blockchain_demo_01.py`)

```python
blockchain = UtdiBlockchain()
blockchain.add_block("Bambang ke Zaky: 5 koin")
blockchain.add_block("Zaky ke Didik: 10 koin")
blockchain.tampilkan_chain()
```

### 6. Struktur Proyek


# TUGAS


---
# KESIMPULAN


---
# REFERENSI






