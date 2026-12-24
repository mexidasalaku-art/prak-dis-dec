# Praktikum Minggu MODUL 12 - Teknologi P2P (Peer-to-Peer)


| | |
| --- | --- |
| **Mata Kuliah** | Praktikum Sistem Terdistribusi dan Terdesentralisasi |   
| **Topik** | Teknologi P2P (Peer-to-Peer) |
| **Nama** | Yesaya Mexi Dasalaku |
| **NIM** | 255410029 | 
| **Kelas** | IF-1 |

---

#  TUJUAN PRAKTIKUM

1. Memahami konsep dan cara kerja jaringan Peer-to-Peer (P2P).
2. Membuat koneksi serta pertukaran pesan antar node menggunakan socket pada Python.
3. Memahami penggunaan Distributed Hash Table (DHT) untuk menyimpan dan mencari data.
4. Membaca metadata file .torrent dan memahami peranannya dalam BitTorrent.
---
#  DASAR TEORI
<p align="justify">Peer-to-Peer (P2P) adalah arsitektur jaringan yang menghubungkan node secara langsung tanpa server pusat sebagai perantara data. Setiap node dapat berperan sebagai client sekaligus server. Teknologi ini digunakan antara lain untuk berbagi file, aplikasi chat, dan permainan.</p>

<p align="justify">Komunikasi antar node dapat dilakukan dengan socket, yaitu titik akhir komunikasi yang dikenali melalui alamat IP dan nomor port. Pada protokol TCP, penerima memakai bind, listen, dan accept, sedangkan pengirim memakai connect. Threading memungkinkan program menerima pesan sambil menunggu masukan pengguna.</p>

<p align="justify">Distributed Hash Table (DHT) membagi tanggung jawab penyimpanan data kepada node-node dalam jaringan. Nama data diubah menjadi kunci dengan fungsi hash, lalu kunci tersebut menentukan node penyimpannya.</p>

<p align="justify">BitTorrent adalah protokol berbagi file secara P2P yang membagi file menjadi potongan-potongan (pieces). File .torrent menyimpan metadata dalam format bencode, seperti alamat tracker, nama file, ukuran, dan hash setiap potongan.</p>

---
#  PEMBAHASAN PRAKTIKUM
## 1. Koneksi antar nodes

simple_chat.py
```python
import socket
import threading
import sys
import time

def terima_pesan(port_saya):
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        server_socket.bind(('0.0.0.0', port_saya))
        server_socket.listen(1)
        print(f"\n[SERVER] Mendengarkan di port {port_saya}...", file=sys.stderr)
        koneksi, alamat_peer = server_socket.accept()
        print(f"\n[SERVER] Terhubung dengan peer: {alamat_peer}", file=sys.stderr)
        while True:
            data = koneksi.recv(1024)
            if not data:
                print("\n[SERVER] Peer memutuskan koneksi.", file=sys.stderr)
                break
            print(f"\n[Peer]: {data.decode('utf-8')}")
    except Exception as e:
        print(f"[SERVER] Error: {e}", file=sys.stderr)
    finally:
        server_socket.close()

def kirim_pesan(ip_tujuan, port_tujuan):
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    print(f"[CLIENT] Mencoba terhubung ke {ip_tujuan}:{port_tujuan}...", file=sys.stderr)
    try:
        client_socket.connect((ip_tujuan, port_tujuan))
        print("[CLIENT] Sukses terhubung!", file=sys.stderr)
        print("Silakan ketik pesan dan tekan Enter (Ketik 'keluar' untuk berhenti):")
        while True:
            pesan = input()
            if pesan.lower() == 'keluar':
                break
            client_socket.sendall(pesan.encode('utf-8'))
    except Exception as e:
        print(f"[CLIENT] Gagal terhubung atau mengirim pesan: {e}", file=sys.stderr)
    finally:
        client_socket.close()

if __name__ == "__main__":
    print("=== Praktikum Modul 12 - Sub 01 ===")
    port_lokal = int(input("Masukkan PORT LOKAL untuk server Anda (contoh: 5001): "))
    thread_server = threading.Thread(target=terima_pesan, args=(port_lokal,))
    thread_server.daemon = True
    thread_server.start() 
    time.sleep(1)
    print("\n--- Konfigurasi Hubungan ke Peer Lain ---")
    ip_target = input("Masukkan IP TARGET (Peer tujuan, contoh: 192.168.1.10 atau localhost): ")
    port_target = int(input("Masukkan PORT TARGET (Port server peer tujuan): "))
    kirim_pesan(ip_target, port_target)
    print("\nProgram Selesai.")
```

<img width="370" height="407" alt="image" src="https://github.com/user-attachments/assets/e78ccf81-777d-4324-a6f4-d8bd4b9a3832" />

#### Pembahasan

<p align="justify">Program simple_chat.py merupakan aplikasi chat peer-to-peer sederhana berbasis socket TCP, sehingga setiap node berperan sebagai server sekaligus client tanpa server pusat. Fungsi terima_pesan membuka port lokal dengan bind, listen, dan accept, lalu menerima pesan dengan recv(1024), sedangkan fungsi kirim_pesan menghubungi peer dengan connect dan mengirim pesan dengan sendall sampai pengguna mengetik keluar. Penerima pesan dijalankan pada thread terpisah agar program dapat menerima dan mengirim secara bersamaan. Pada percobaan, dua node pada port 5001 dan 5002 dapat bertukar pesan, dengan syarat port tujuan sudah mendengarkan sebelum dihubungi.</p>

---

# TUGAS 1
### 1. Jalankan program tersebut sehingga muncul chat antar node satu dengan node lainnya. SIla bereksperimen dengan cara menjalankan program tersebut. Capture hasilnya dan masukkan dalam laporan.

```python
python3 simple_chat.py
```

#### Pembahasan
<p align="justify">Pada langkah ini, perintah python3 simple_chat.py digunakan untuk menjalankan program Simple Chat melalui terminal. Perintah tersebut berfungsi untuk mengeksekusi file Python bernama simple_chat.py sehingga program dapat berjalan dan digunakan untuk melakukan komunikasi sederhana antara pengguna. Setelah program berhasil dijalankan, pengguna dapat memasukkan pesan dan melihat respons yang diberikan oleh program sesuai dengan kode yang telah dibuat.</p>

<img width="592" height="235" alt="02" src="https://github.com/user-attachments/assets/fc5e85b2-baf3-4203-993a-7cc4a807d0b8" />

#### Pembahasan
<p align="justify">Berdasarkan hasil percobaan, node pertama membuka port 5001 sebagai server lalu terhubung sebagai client ke node kedua pada port 5002 melalui localhost, yang ditandai dengan pesan "Sukses terhubung!". Node kedua kemudian terhubung balik ke node pertama, terlihat dari alamat peer 127.0.0.1 dengan port 65487, yaitu port sementara yang dipilih otomatis oleh sistem operasi di sisi pengirim. Setelah kedua koneksi terbentuk, node pertama mengirim pesan "halo dari peer 1" dan menerima balasan "halo dari peer 2" dengan awalan [Peer]:. Hal ini menunjukkan bahwa setiap node dapat berperan sebagai server sekaligus client, sehingga keduanya dapat bertukar pesan secara langsung tanpa server pusat, dengan bantuan thread yang memungkinkan program menerima pesan sambil menunggu pengguna mengetik.</p>

<img width="518" height="243" alt="03" src="https://github.com/user-attachments/assets/8b96b117-64cf-457d-b9b9-bad63c5f941f" />

#### Pembahasan
<p align="justify">Berdasarkan hasil percobaan pada node kedua, program membuka port 5002 sebagai server dan menerima koneksi dari node pertama yang beralamat 127.0.0.1 dengan port sementara 51013. Node kedua kemudian berperan sebagai client dengan menghubungi port 5001 melalui localhost hingga muncul pesan "Sukses terhubung!", lalu menerima pesan "halo dari peer 1" dan membalas dengan "halo dari peer 2". Pesan [SERVER] yang muncul di tengah pengisian IP target terjadi karena penerima koneksi berjalan pada thread terpisah, sehingga dapat bekerja sementara program menunggu masukan pengguna. Hal ini menunjukkan bahwa setiap node dapat menjadi server sekaligus client dan bertukar pesan dua arah secara langsung tanpa server pusat.</p>

### 2. Jelaskan bagian dalam program tersebut yang digunakan untuk:

#### a. Membuka Port
Port untuk menerima pesan dibuka di fungsi terima_pesan. Program memasang port lokal yang dimasukkan pengguna, membuatnya siap menunggu koneksi, lalu menerima koneksi dari peer.
```python
server_socket.bind(('0.0.0.0', port_saya))
server_socket.listen(1)
koneksi, alamat_peer = server_socket.accept()
```
Untuk mengirim pesan, program menghubungi port milik peer di fungsi kirim_pesan. Port lokal di sisi pengirim dipilih otomatis oleh sistem operasi.
```python
client_socket.connect((ip_tujuan, port_tujuan))
```

#### b. Menerima pesan
<p align="justify">Pesan yang masuk dibaca berulang kali, maksimal 1024 byte sekali baca. Data byte tersebut diubah menjadi teks lalu ditampilkan dengan awalan [Peer]:. Jika data kosong, berarti peer telah memutuskan koneksi.</p>

```python
while True:
    data = koneksi.recv(1024)
    if not data:
        print("\n[SERVER] Peer memutuskan koneksi.", file=sys.stderr)
        break
    print(f"\n[Peer]: {data.decode('utf-8')}")
```

#### c. Mengirim pesan
Teks yang diketik pengguna diubah menjadi byte, lalu dikirim seluruhnya ke peer. Proses ini berulang sampai pengguna mengetik keluar.
```python
while True:
    pesan = input()
    if pesan.lower() == 'keluar':
        break
    client_socket.sendall(pesan.encode('utf-8'))
```
### 2. DHT (Distributed Hash Table)

dhy.py

```python
import hashlib

def hitung_hash_8bit(teks):
    sha1 = hashlib.sha1(teks.encode('utf-8')).hexdigest()
    return int(sha1[-2:], 16)

class NodeP2P:
    def __init__(self, nama_node):
        self.nama = nama_node
        self.id = hitung_hash_8bit(nama_node)
        self.penyimpanan_lokal = {}
        print(f"Node '{self.nama}' berhasil dibuat dengan ID: {self.id}")

class LingkaranDHT:
    def __init__(self):
        self.daftar_node = []

    def tambah_node(self, node):
        self.daftar_node.append(node)
        self.daftar_node.sort(key=lambda x: x.id)

    def cari_node_terdekat(self, key_data):
        for node in self.daftar_node:
            if node.id >= key_data:
                return node
        return self.daftar_node[0]

    def simpan_data(self, nama_file, isi_konten):
        key_data = hitung_hash_8bit(nama_file)
        node_target = self.cari_node_terdekat(key_data)
        node_target.penyimpanan_lokal[key_data] = (nama_file, isi_konten)
        print(f"[SIMPAN] File '{nama_file}' (Key ID: {key_data}) disimpan di Node '{node_target.nama}' (Node ID: {node_target.id})")

    def cari_data(self, nama_file):
        key_data = hitung_hash_8bit(nama_file)
        node_target = self.cari_node_terdekat(key_data)
        print(f"\n[PENCARIAN] Mencari file '{nama_file}' dengan Key ID: {key_data}...")
        print(f"[ROUTING] Request diarahkan ke Node terdekat: '{node_target.nama}' (Node ID: {node_target.id})")
        if key_data in node_target.penyimpanan_lokal:
            nama, konten = node_target.penyimpanan_lokal[key_data]
            print(f"[SUKSES] Data ditemukan! Isi konten: '{konten}'")
        else:
            print("[GAGAL] Data tidak ditemukan di jaringan.")

if __name__ == "__main__":
    print("=== Praktikum Modul 12 - Teknologi P2P - Simulasi Distributed Hash Table (DHT) ===")
    dht = LingkaranDHT()
    node_a = NodeP2P("Node A")
    node_b = NodeP2P("Node B")
    node_c = NodeP2P("Node C")
    dht.tambah_node(node_a)
    dht.tambah_node(node_b)
    dht.tambah_node(node_c)
    print("\nUrutan Node dalam Lingkaran DHT (Ring):")
    for n in dht.daftar_node:
        print(f" -> Node ID: {n.id} ({n.nama})")
    dht.simpan_data("tugas_jaringan.pdf", "Konten: Laporan Praktikum Modul 1")
    dht.simpan_data("foto_makrab.jpg", "Konten: Data biner gambar makrab angkatan")
    dht.simpan_data("source_code.py", "Konten: print('Hello P2P')")
    dht.cari_data("tugas_jaringan.pdf")
    dht.cari_data("source_code.py")
    dht.cari_data("praktikum.py")
    
   ```
    
<img width="416" height="429" alt="image" src="https://github.com/user-attachments/assets/b069717a-0383-49c3-9d25-9eb872ae6d3f" />

#### Pembahasan

<p align="justify">Program dht.py menyimulasikan Distributed Hash Table (DHT) dengan tiga node yang tersusun melingkar. Nama node dan nama file diubah menjadi ID menggunakan hash SHA-1, lalu setiap file disimpan pada node pertama yang ID-nya sama atau lebih besar daripada ID file (jika tidak ada, kembali ke node pertama). Pencarian memakai perhitungan yang sama, sehingga program langsung menuju node penyimpan tanpa server pusat. Hasilnya, tugas_jaringan.pdf dan source_code.py ditemukan, sedangkan praktikum.py tidak ditemukan karena tidak pernah disimpan.</p>

# TUGAS 2
### 1. Menjalankan program tersebut

```python
notepad dht.py
```
<img width="722" height="337" alt="05" src="https://github.com/user-attachments/assets/1feb0ad9-64e1-4ba9-a696-fde618a1a3ea" />

#### Pembahasan
<p align="justify">Berdasarkan hasil program, tiga node memperoleh ID dari hash namanya, yaitu Node C (92), Node A (129), dan Node B (217), lalu tersusun dalam lingkaran DHT menurut urutan ID tersebut. Setiap file disimpan pada node pertama yang ID-nya sama atau lebih besar daripada Key ID file, sehingga tugas_jaringan.pdf (115) dan foto_makrab.jpg (124) disimpan di Node A, sedangkan source_code.py (159) disimpan di Node B. Pada saat pencarian, perhitungan yang sama digunakan untuk mengarahkan permintaan langsung ke node penyimpan, sehingga tugas_jaringan.pdf dan source_code.py berhasil ditemukan. Sebaliknya, praktikum.py (68) diarahkan ke Node C tetapi gagal ditemukan karena file tersebut tidak pernah disimpan. Hasil ini menunjukkan bahwa DHT dapat menentukan lokasi data melalui nilai hash tanpa memerlukan server pusat.</p>

### 2. Penjelasan singkat, apa yang dilakukan oleh program tersebut!

<p align="justify">Program memberi output tersebut karena file .torrent berisi metadata dalam format bencode, bukan isi file yang akan diunduh. Program membuka file dalam mode biner, men-decode isinya dengan bcoding.bdecode, lalu menampilkan alamat tracker dari kunci announce serta nama file, ukuran file, dan ukuran piece dari kunci info. Info hash diperoleh dengan meng-encode kembali bagian info lalu menghitung SHA-1-nya, sehingga menghasilkan identitas unik torrent. Jumlah piece dihitung dari panjang data pieces dibagi 20, karena setiap hash SHA-1 berukuran 20 byte. Jika suatu kunci tidak terdapat di dalam file, nilai yang ditampilkan adalah None.</p>

### 3. Dari program tersebut, jelaskan bagaimana DHT bisa digunakan untuk proses pencarian data yang berada pada node lainnya. Buat algoritmanya.
<p align="justify">Agar program lebih fleksibel, nama file yang sebelumnya ditulis langsung di dalam kode diubah menjadi argumen yang diberikan saat program dijalankan. Modul sys ditambahkan, lalu nama file dibaca melalui sys.argv[1]. Program juga memeriksa jumlah argumen dan menampilkan petunjuk pemakaian jika nama file tidak diberikan. Dengan perubahan ini, file torrent apa pun dapat dibaca tanpa mengubah kode, misalnya dengan perintah python read_torrent.py namafile.torrent.</p>

### 3. Torrent

<img width="587" height="388" alt="06" src="https://github.com/user-attachments/assets/19466356-f2ea-4969-b0f7-1035d2f2ef1b" />

#### Pembahasan
<p align="justify">Ini tampilan halaman FreeBSD di situs FOSS Torrents. Untuk sampai ke sini bisa lewat menu Distributions, lalu BSD Distros, kemudian pilih FreeBSD. Situs ini memang menyediakan file torrent untuk berbagai sistem operasi dan software gratis. Di halaman tersebut terlihat tanggal 15 Desember 2026, beserta jumlah orang yang melihat (28.556) dan jumlah unduhan (45.925). Dari halaman inilah saya mengambil file .torrent untuk dipakai pada praktikum.</p>

<img width="563" height="379" alt="07" src="https://github.com/user-attachments/assets/333344cc-677c-42c6-9cdd-e9bf359893c5" />

#### Pembahasan
<p align="justify">Setelah halaman digulir ke bawah, muncul daftar FreeBSD 15.2 untuk amd64. Ada tiga pilihan yang terlihat, yaitu Boot Only (526 MiB), Disc (1,3 GiB), dan DVD (4,4 GiB). Saya memilih Boot Only karena ukurannya paling kecil, lalu menekan tombol torrent untuk mengunduh filenya. File ISO-nya sendiri tidak saya unduh, karena program hanya perlu membaca informasi yang ada di dalam file .torrent.</p>

read_torrent.py
```python
import sys
import bcoding
import hashlib

def baca_metadata_torrent(path_file_torrent):
    print(f"=== ANALISIS METADATA TORRENT: {path_file_torrent} ===")
    try:
        with open(path_file_torrent, 'rb') as f:
            data_torrent = bcoding.bdecode(f)
        print(f"[TRACKER URL] : {data_torrent.get('announce')}")
        info = data_torrent.get('info')
        if info:
            print(f"[NAMA FILE]   : {info.get('name')}")
            print(f"[UKURAN FILE] : {info.get('length')} bytes")
            print(f"[UKURAN PIECE]: {info.get('piece length')} bytes")
            info_bencoded = bcoding.bencode(info)
            info_hash = hashlib.sha1(info_bencoded).hexdigest()
            print(f"[INFO HASH]   : {info_hash}")
            jumlah_pieces = len(info.get('pieces')) // 20
            print(f"[TOTAL PIECES]: {jumlah_pieces} potongan")
    except FileNotFoundError:
        print("Gagal: File .torrent tidak ditemukan. Pastikan path benar.")
    except Exception as e:
        print(f"Error saat membaca torrent: {e}")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Cara pakai: python read_torrent.py namafile.torrent")
        sys.exit(1)
    baca_metadata_torrent(sys.argv[1])
 ```
<img width="263" height="223" alt="09" src="https://github.com/user-attachments/assets/a66c1b9a-fb9f-4c97-8b7d-e778822a274a" />

#### Pembahasan
<p align="justify">Program tersebut digunakan untuk membaca dan menganalisis metadata dari sebuah file .torrent dengan memanfaatkan beberapa modul Python, yaitu sys, bcoding, dan hashlib. Fungsi baca_metadata_torrent() bertugas membuka file torrent dalam mode biner, kemudian mengambil informasi seperti URL tracker, nama file, ukuran file, ukuran setiap piece, nilai Info Hash, serta jumlah keseluruhan piece. Program juga dilengkapi dengan penanganan kesalahan menggunakan try-except untuk menampilkan pesan apabila file tidak ditemukan atau terjadi kesalahan saat proses pembacaan. Selain itu, penggunaan sys.argv memungkinkan pengguna memasukkan nama file torrent melalui terminal sehingga file yang dianalisis dapat diganti tanpa harus mengubah kode program.</p>

## Tugas 3
### 1. Jalankan program tersebut

```python
python read_torrent.py FreeBSD-15.2-RELEASE-amd64-bootonly.iso.torrent
```

Torrent berhasil. Semua program di Modul 12 sudah jalan. Screenshot ini bisa dipakai untuk Torrent nomor 1 dan 3, karena perintahnya memperlihatkan nama file diberikan sebagai argumen.

<img width="947" height="136" alt="08" src="https://github.com/user-attachments/assets/e07353d6-b1c4-4f36-90a2-a2402c7dde3a" />

#### Pembahasan
<p align="justify">Program menampilkan output tersebut karena file .torrent berisi metadata dalam format bencode, bukan isi file ISO. Program men-decode file itu lalu membaca alamat tracker, yaitu udp://fosstorrents.com:6969/announce, serta nama file FreeBSD-15.2-RELEASE-amd64-bootonly.iso dari bagian info. Ukuran file adalah 551.546.880 byte (sekitar 526 MiB) dan dibagi ke dalam potongan berukuran 262.144 byte (256 KiB), sehingga terdapat 2.104 potongan, dengan potongan terakhir berukuran lebih kecil, yaitu 258.048 byte. Info hash a80d47c05da4a75019143b76b1f3ce288345e8e2 diperoleh dari hash SHA-1 bagian info dan menjadi identitas unik torrent tersebut.</p>



### 2. Jelaskan mengapa program tersebut memberi output seperti saat dijalankan.
<p align="justify">File .torrent tidak berisi file ISO, melainkan metadata dalam format bencode. Program men-decode file tersebut, lalu menampilkan alamat tracker dari kunci announce serta nama file, ukuran file (551.546.880 byte atau sekitar 526 MiB), dan ukuran piece (262.144 byte) dari kunci info. Info hash diperoleh dengan menghitung SHA-1 dari bagian info dan menjadi identitas unik torrent. Total 2.104 potongan didapat dari panjang data pieces dibagi 20, karena setiap hash SHA-1 berukuran 20 byte.</p>

### 3.Ubahlah program tersebut sehingga lebih fleksibel: nama file .torrent yang akan dilihat metadata-nya menjadi argumen / parameter dari read_torrent.py. Contoh cara menjalankan:

<p align="justify">untuk menghindari penulisan nama file .torrent secara langsung di dalam kode program, digunakan modul bawaan Python yaitu sys untuk mengambil input dari argumen baris perintah melalui sys.argv[1]. Program juga dilengkapi dengan pengecekan len(sys.argv) < 2 untuk memastikan apakah nama file sudah dimasukkan. Jika belum, program akan menampilkan petunjuk penggunaan, sedangkan jika sudah tersedia, nama file tersebut akan diteruskan ke fungsi baca_metadata_torrent(). Dengan demikian, pengguna dapat memeriksa berbagai file torrent hanya dengan mengganti nama file pada perintah terminal tanpa perlu mengedit kode program.</p>

```python
import sys
import bcoding
import hashlib

def baca_metadata_torrent(path_file_torrent):
    print(f"=== ANALISIS METADATA TORRENT: {path_file_torrent} ===")
    try:
        with open(path_file_torrent, 'rb') as f:
            data_torrent = bcoding.bdecode(f)
        print(f"[TRACKER URL] : {data_torrent.get('announce')}")
        info = data_torrent.get('info')
        if info:
            print(f"[NAMA FILE]   : {info.get('name')}")
            print(f"[UKURAN FILE] : {info.get('length')} bytes")
            print(f"[UKURAN PIECE]: {info.get('piece length')} bytes")
            info_bencoded = bcoding.bencode(info)
            info_hash = hashlib.sha1(info_bencoded).hexdigest()
            print(f"[INFO HASH]   : {info_hash}")
            jumlah_pieces = len(info.get('pieces')) // 20
            print(f"[TOTAL PIECES]: {jumlah_pieces} potongan")
    except FileNotFoundError:
        print("Gagal: File .torrent tidak ditemukan. Pastikan path benar.")
    except Exception as e:
        print(f"Error saat membaca torrent: {e}")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Cara pakai: python read_torrent.py namafile.torrent")
        sys.exit(1)
    baca_metadata_torrent(sys.argv[1])
```
<img width="252" height="218" alt="image" src="https://github.com/user-attachments/assets/d43df72f-2dcd-4beb-9d40-2668375e3b81" />


jalankan kode dibawah ini;

```python
python3 read_torrent.py linuxmint-22.3-cinnamon-64bit.iso.torrent
```

<img width="947" height="124" alt="image" src="https://github.com/user-attachments/assets/70cc0466-7c42-456c-a9d7-8a1d901ba056" />

#### Pembahasan
<p align="justify">Pada tahap ini, program berhasil dijalankan melalui terminal dengan memasukkan nama file FreeBSD-15.2-RELEASE-amd64-bootonly.iso.torrent sebagai argumen. Program kemudian membaca dan menampilkan informasi metadata dari file torrent tersebut, meliputi URL tracker udp://fosstorrents.com:6969/announce, nama file ISO, ukuran file sebesar 551.546.880 bytes, serta ukuran setiap piece sebesar 262.144 bytes. Selain itu, program berhasil menghasilkan nilai Info Hash menggunakan algoritma SHA-1 dan menghitung jumlah keseluruhan sebanyak 2.104 pieces. Hasil tersebut menunjukkan bahwa proses pembacaan dan analisis metadata torrent berhasil dilakukan sesuai dengan fungsi program yang telah dibuat.</p>

---
# KESIMPULAN
<p align="justify">Praktikum ini menunjukkan bahwa node dalam jaringan P2P dapat berkomunikasi langsung tanpa server pusat. Pada program chat, dua node berhasil bertukar pesan melalui port 5001 dan 5002, dengan syarat port tujuan sudah dalam keadaan mendengarkan. Pada simulasi DHT, lokasi data ditentukan melalui perhitungan hash, sehingga pencarian dapat langsung diarahkan ke node yang bertanggung jawab. Pada percobaan torrent, metadata file FreeBSD berhasil dibaca, yaitu ukuran 551.546.880 byte yang terbagi menjadi 2.104 potongan. Penggunaan argumen sys.argv juga membuat program lebih fleksibel.</p>

---
# REFERENSI
1. Purnomosidi D. P., Bambang. Modul 12: Teknologi P2P (Peer-to-Peer), Praktikum Sistem Terdistribusi dan Terdesentralisasi. Universitas Teknologi Digital Indonesia.
2. Python Software Foundation. socket: Low-level networking interface. https://docs.python.org/3/library/socket.html
3. Python Software Foundation. hashlib: Secure hashes and message digests. https://docs.python.org/3/library/hashlib.html
4. Cohen, B. BEP 3: The BitTorrent Protocol Specification. https://www.bittorrent.org/beps/bep_0003.html
5. Loewenstern, A. dan Norberg, A. BEP 5: DHT Protocol. https://www.bittorrent.org/beps/bep_0005.html
6. Stoica, I., dkk. (2001). Chord: A Scalable Peer-to-peer Lookup Service for Internet Applications. ACM SIGCOMM.
7. FOSS Torrents. https://fosstorrents.com/

