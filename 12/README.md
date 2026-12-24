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

---
#  DASAR TEORI

<p align="justify"></p>

---
#  PEMBAHASAN PRAKTIKUM
## 0. 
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

---

# TUGAS 1
## 1. Jalankan program tersebut sehingga muncul chat antar node satu dengan node lainnya. SIla bereksperimen dengan cara menjalankan program tersebut. Capture hasilnya dan masukkan dalam laporan.

```python
python3 simple_chat.py
```

#### Pembahasan
<p align="justify">Pada langkah ini, perintah python3 simple_chat.py digunakan untuk menjalankan program Simple Chat melalui terminal. Perintah tersebut berfungsi untuk mengeksekusi file Python bernama simple_chat.py sehingga program dapat berjalan dan digunakan untuk melakukan komunikasi sederhana antara pengguna. Setelah program berhasil dijalankan, pengguna dapat memasukkan pesan dan melihat respons yang diberikan oleh program sesuai dengan kode yang telah dibuat.</p>

<img width="592" height="235" alt="02" src="https://github.com/user-attachments/assets/fc5e85b2-baf3-4203-993a-7cc4a807d0b8" />

#### Pembahasan

<img width="518" height="243" alt="03" src="https://github.com/user-attachments/assets/8b96b117-64cf-457d-b9b9-bad63c5f941f" />

#### Pembahasan

## 2. 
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


# TUGAS 2
# TUGAS 3

##


---
# KESIMPULAN
<p align="justify"></p>

---
# REFERENSI


