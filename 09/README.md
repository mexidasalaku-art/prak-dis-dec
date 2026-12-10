# Praktikum Minggu MODUL 09 - Arsitektur Microservices untuk Sistem Terdistribusi:GraphQL dan gRPC


| | |
| --- | --- |
| **Mata Kuliah** | Praktikum Sistem Terdistribusi dan Terdesentralisasi | 
| **Topik** | Arsitektur Microservices untuk Sistem Terdistribusi:GraphQL dan gRPC |
| **Nama** | Yesaya Mexi Dasalaku | 
| **NIM** | 255410029 | 
| **Kelas** | IF-1 |

---

#  TUJUAN PRAKTIKUM

- Memahami konsep arsitektur microservices pada sistem terdistribusi, yaitu frontend yang meminta layanan ke backend berupa service.
- Membangun server GraphQL dengan pustaka Strawberry yang mengambil data dari database SQLite.
- Mengakses server GraphQL melalui GraphQL Explorer dan melalui script client menggunakan pustaka gql.
- Memahami cara kerja gRPC dan Protocol Buffers, mulai dari mendefinisikan service.proto sampai - mengompilasinya menjadi stub.
- Membangun gRPC server dan client untuk mengambil data berdasarkan id, termasuk menangani data yang tidak ditemukan.
- Mengelola lingkungan kerja Python dengan uv dan virtual environment di tiap direktori.

---
#  DASAR TEORI
#### Microservices.
<p align="justify">Microservices adalah arsitektur yang memecah perangkat lunak menjadi beberapa layanan kecil yang berdiri sendiri dan berkomunikasi lewat jaringan. Frontend (UI/UX) menjadi titik interaksi dengan pengguna, lalu meminta layanan ke backend yang berupa service. Layanan seperti itu umumnya dibuat dengan REST API, GraphQL, atau gRPC (Newman, 2021).</p>

#### GraphQL
<p align="justify">GraphQL adalah spesifikasi query language untuk API di sisi server. Berbeda dengan REST yang mengandalkan banyak endpoint dengan bentuk respons tetap, GraphQL biasanya memakai satu endpoint, dan client menentukan sendiri field apa yang ingin diambil. Karena itu respons hanya berisi data yang diminta (GraphQL Foundation, 2021). Pada praktikum ini server dibuat dengan Strawberry, pustaka Python yang mendefinisikan skema lewat anotasi tipe, sedangkan client memakai pustaka gql.</p>

#### gRPC dan Protocol Buffers
<p align="justify">gRPC (gRPC Remote Procedure Calls) adalah mekanisme komunikasi antara dua node yang memakai Protocol Buffers sebagai format serialisasi data. Struktur pesan dan layanan didefinisikan dalam file .proto, lalu dikompilasi menjadi stub yang dipakai server maupun client. Karena itu file proto dan hasil kompilasi di kedua sisi harus sama (gRPC Authors, 2024). Komunikasi berjalan di atas HTTP/2, dan kegagalan dilaporkan dengan kode status seperti NOT_FOUND.</p>

#### SQLite dan SQLModel
<p align="justify">SQLite adalah database relasional yang disimpan dalam satu file. SQLModel dipakai untuk memetakan tabel ke kelas Python sehingga data bisa dibaca lewat select tanpa menulis SQL manual (Ramírez, 2024).</p>

#### uv dan virtual environment
<p align="justify">uv adalah pengelola paket dan versi Python. Virtual environment memisahkan dependensi tiap direktori kerja supaya paket antarproyek tidak saling bentrok (Astral, 2024).</p>

---
#  PEMBAHASAN PRAKTIKUM
## 0. Persiapan
### 0.1 Pin Python dengan uv

Menampilkan daftar versi Python yang tersedia dengan uv

```python
cd D:\Kuliah Mexi\SEMESTER 3\PRAKTIKUM SISTEM TERDISTRIBUSI DAN TERDESENTRALISASI\modul-08
uv python list
```
<img width="817" height="434" alt="01" src="https://github.com/user-attachments/assets/b10c01ba-abcb-44e5-8e34-e602a146dc4c" />

#### Pembahasan

<p align="justify">Gambar ini menampilkan hasil perintah uv python list di Command Prompt Windows, yaitu daftar semua versi interpreter Python yang dikenali oleh uv, baik yang sudah terpasang maupun yang masih bisa diunduh. Entri yang menampilkan lokasi file python.exe (berwarna biru) berarti sudah terpasang di komputer: CPython 3.15.0 di AppData\Local\Programs\Python\Python315, CPython 3.14.8 dan 3.14.4 yang dikelola uv di AppData\Roaming\uv\python (3.14.8 juga punya shim di .local\bin\python3.14.exe), CPython 3.14.4 dari instalasi Python biasa di Python314, serta CPython 3.13.0 bawaan Laragon di C:\laragon\bin\python\python-3.13. Entri bertuliskan <download available> belum terpasang tetapi bisa diunduh uv kapan saja, mulai dari CPython 3.16.0a2 (versi alpha), 3.15.2, 3.14.10, dan seri 3.13 sampai 3.8, varian freethreaded (tanpa GIL), hingga implementasi alternatif seperti PyPy dan GraalPy. Perlu dicatat bahwa prompt masih berada di C:\Users\HP>, karena perintah cd tanpa opsi /d tidak berpindah drive dari C: ke D:, sehingga folder modul-08 sebenarnya belum aktif. Hal ini tidak memengaruhi uv python list, tetapi akan berpengaruh saat Anda membuat proyek atau virtual environment di folder tersebut (gunakan cd /d D:\...).</p>


Menetapkan (pin) versi Python 3.14 pada direktori kerja

```python
uv python pin 3.14 --managed-python
type .python-version
```

<img width="475" height="38" alt="02" src="https://github.com/user-attachments/assets/2e3babb8-1925-4dfa-ac47-34fcbbca4893" />

#### Pembahasan

<p align="justify">Perintah uv python pin 3.14 --managed-python menetapkan versi Python 3.14 untuk direktori kerja saat ini dengan menulis file .python-version yang berisi 3.14. Opsi --managed-python membuat uv hanya memakai Python yang diunduh dan dikelola uv sendiri, bukan instalasi Python lain di sistem. Pesan Pinned '.python-version' to '3.14' menandakan perintah berhasil.</p>


Memverifikasi isi file .python-version

<img width="482" height="37" alt="03_Persiapan" src="https://github.com/user-attachments/assets/58b99d4a-5278-45d9-9083-6980e06e0b3c" />

#### Pembahasan

<p align="justify">Perintah type .python-version menampilkan isi file .python-version di Command Prompt, dan hasilnya 3.14. Ini membuktikan bahwa perintah uv python pin sebelumnya benar-benar membuat file tersebut dengan versi Python 3.14 sebagai isinya, sehingga uv akan memakai versi ini untuk proyek di folder tersebut.</p>



## 1. GraphQL
### 1.1 GraphQL Server

```python
cd /d "D:\Kuliah Mexi\SEMESTER 3\PRAKTIKUM SISTEM TERDISTRIBUSI DAN TERDESENTRALISASI\modul-08\src\graphql\server"
```

Membuat virtual environment dengan uv

```python
uv venv
.venv\Scripts\activate
```

<img width="758" height="74" alt="04" src="https://github.com/user-attachments/assets/2a0edc44-1f2b-4dd6-bf7d-7e5bc5f8e9a6" />

#### Pembahasan

<p align="justify">Perintah uv venv dijalankan di folder D:\Kuliah Mexi\...\modul-08\src\graphql\server untuk membuat virtual environment, yaitu lingkungan Python terisolasi khusus proyek ini, sehingga paket yang dipasang (misalnya library GraphQL untuk server) tidak bercampur dengan Python global atau proyek lain. Baris Using CPython 3.14.8 menunjukkan interpreter yang dipakai, yaitu Python 3.14.8 yang dikelola uv. Baris Creating virtual environment at: .venv berarti uv membuat folder tersembunyi .venv di dalam folder server yang berisi salinan interpreter dan tempat penyimpanan paket. Baris Activate with: .venv\Scripts\activate adalah petunjuk mengaktifkannya di Command Prompt Windows; setelah aktif, prompt biasanya diawali (server) atau (.venv), dan perintah seperti uv pip install akan memasang paket ke lingkungan ini saja.</p>

Instalasi Dependensi GraphQL

```python
uv pip install -r requirements.txt
```
<img width="959" height="293" alt="05" src="https://github.com/user-attachments/assets/f99bccf3-2add-47da-8b59-8a38fbdca209" />

#### Pembahasan

<p align="justify">Pada tahap ini dilakukan instalasi seluruh dependensi yang dibutuhkan untuk menjalankan server GraphQL menggunakan perintah uv pip install -r requirements.txt. Proses instalasi berhasil diselesaikan dengan total 13 paket yang berhasil dipasang, termasuk Strawberry GraphQL, Pydantic, dan SQLAlchemy. Meskipun muncul peringatan terkait hardlink, instalasi tetap berjalan dengan baik karena sistem menggunakan metode penyalinan file sebagai alternatif.</p>

Instalasi Strawberry GraphQL CLI dan Menjalankan Server
```python
strawberry dev graphql-server
```

<img width="953" height="411" alt="06" src="https://github.com/user-attachments/assets/eb258a08-6635-4e27-9459-2bf005d79e58" />

#### Pembahasan

<p align="justify">Pada tahap ini dilakukan instalasi Strawberry GraphQL CLI menggunakan perintah uv pip install "strawberry-graphql[cli]" untuk menambahkan fitur pendukung dalam menjalankan server GraphQL. Instalasi berhasil dengan 18 paket yang terpasang. Selanjutnya, server dijalankan menggunakan perintah strawberry dev graphql-server dan berhasil aktif pada alamat http://0.0.0.0:8000/graphql, sehingga server GraphQL siap digunakan untuk pengujian dan pengembangan API.</p>

Buka http://localhost:8000/graphql di browser

```python
http://0.0.0.0:8000/graphql
```
Lalu tulis query berikut:

```python
{
  sdms {
    id
    kodeDept
    npp
    nama
    aktif
    gaji
  }
}
```

<img width="464" height="374" alt="07_1 1" src="https://github.com/user-attachments/assets/10a7d8f8-7c43-47bb-9006-de55aabb3085" />

#### Pembahasan

<p align="justify">Pada tahap ini dilakukan pengujian query GraphQL untuk menampilkan data karyawan (SDM) melalui GraphQL Playground. Query yang dijalankan mengambil beberapa atribut, yaitu id, kodeDept, npp, nama, aktif, dan gaji. Hasil pengujian berhasil menampilkan tiga data karyawan beserta informasi masing-masing dalam format JSON. Hal ini menunjukkan bahwa server GraphQL telah berjalan dengan baik dan mampu mengambil serta menampilkan data sesuai dengan atribut yang diminta.</p>

### 1.2 GraphQL Client
Membuat Virtual Environment pada GraphQL Client
```python
cd /d "D:\Kuliah Mexi\SEMESTER 3\PRAKTIKUM SISTEM TERDISTRIBUSI DAN TERDESENTRALISASI\modul-08\src\graphql\client"
uv venv
```

<img width="923" height="124" alt="08" src="https://github.com/user-attachments/assets/42717ca8-b00f-48c1-87f4-0f7fac29a38f" />

#### Pembahasan

<p align="justify">Pada tahap ini dilakukan pembuatan virtual environment pada direktori client menggunakan perintah uv venv. Proses menggunakan Python versi 3.14.8 dan berhasil membuat ulang lingkungan virtual dengan nama .venv setelah memberikan konfirmasi untuk mengganti lingkungan yang sudah ada. Virtual environment ini berfungsi untuk memisahkan dependensi proyek client agar instalasi dan pengelolaan paket Python dapat berjalan lebih teratur tanpa mengganggu lingkungan Python lainnya.</p>

Aktivasi Virtual Environment dan Instalasi Dependensi Client

```python
.venv\Scripts\activate
uv pip install -r requirements.txt
```

<img width="948" height="344" alt="09" src="https://github.com/user-attachments/assets/e5ba9579-41e9-4be1-9964-f83c2250a44a" />

#### Pembahasan

<p align="justify">Pada tahap ini dilakukan aktivasi virtual environment menggunakan perintah .venv\Scripts\activate, kemudian dilanjutkan dengan instalasi seluruh dependensi client menggunakan perintah uv pip install -r requirements.txt. Proses instalasi berhasil dengan total 14 paket yang terpasang, termasuk graphql-core, aiohttp, dan gql yang diperlukan untuk mendukung komunikasi antara client dan server GraphQL. Dengan demikian, lingkungan client telah berhasil disiapkan untuk menjalankan dan mengakses layanan GraphQL.</p>

Menjalankan Program Client GraphQL

```python
python graphql-client.py
```

<img width="946" height="125" alt="10_1 2" src="https://github.com/user-attachments/assets/168efd36-8743-46f6-8e90-ca24a1298eb1" />

#### Pembahasan

<p align="justify">Pada tahap ini dilakukan pengujian program client GraphQL menggunakan perintah python graphql-client.py. Program berhasil dijalankan dan menampilkan data karyawan yang diperoleh dari server GraphQL, meliputi ID, kode departemen, NPP, nama, status aktif, dan gaji. Hasil tersebut menunjukkan bahwa client berhasil terhubung dan melakukan pengambilan data dari server GraphQL dengan baik, sehingga komunikasi antara client dan server telah berjalan sesuai harapan.</p>

## 2. gRPC
### 2.1 gRPC Server
Membuat Virtual Environment pada gRPC Server
```python
cd /d "D:\Kuliah Mexi\SEMESTER 3\PRAKTIKUM SISTEM TERDISTRIBUSI DAN TERDESENTRALISASI\modul-08\src\grpc\server"
uv venv
```

<img width="479" height="122" alt="11" src="https://github.com/user-attachments/assets/c9753f9e-34a4-4da6-8bb1-86935fa66d77" />

#### Pembahasan

<p align="justify">Pada tahap ini dilakukan pembuatan virtual environment untuk proyek gRPC Server menggunakan perintah uv venv pada direktori grpc\server. Proses menggunakan Python versi 3.14.8 dan berhasil membuat lingkungan virtual dengan nama .venv. Lingkungan ini berfungsi untuk memisahkan kebutuhan pustaka Python khusus server gRPC agar proses instalasi dependensi dan pengembangan program dapat berjalan lebih terstruktur.</p>


Aktivasi Virtual Environment dan Instalasi Dependensi gRPC Server
```python
.venv\Scripts\activate
uv pip install -r requirements.txt
```

<img width="472" height="380" alt="12" src="https://github.com/user-attachments/assets/7c127fbd-b200-4834-846b-bd64008ed8bf" />

#### Pembahasan

<p align="justify">Pada tahap ini dilakukan aktivasi virtual environment menggunakan perintah .venv\Scripts\activate, kemudian dilanjutkan dengan instalasi dependensi server gRPC melalui perintah uv pip install -r requirements.txt. Proses instalasi berhasil dengan total 10 paket yang terpasang, termasuk grpcio, grpcio-tools, protobuf, dan SQLAlchemy yang dibutuhkan untuk mendukung komunikasi gRPC serta pengelolaan data. Dengan demikian, kebutuhan pustaka pada lingkungan server gRPC telah berhasil disiapkan.</p>


Generate File Python dari Proto
```python
python -m grpc_tools.protoc -I. --python_out=. --grpc_python_out=. service.proto
dir service_pb2*
```

<img width="464" height="259" alt="13" src="https://github.com/user-attachments/assets/33774200-f446-48b4-9f95-4c05df71a509" />

#### Pembahasan

<p align="justify">Pada langkah ini dilakukan proses generate file Python berdasarkan file service.proto menggunakan perintah python -m grpc_tools.protoc. Perintah tersebut menghasilkan dua file, yaitu service_pb2.py yang berisi definisi pesan (message) dan service_pb2_grpc.py yang berisi kode komunikasi gRPC. Setelah proses berhasil, perintah dir service_pb2* digunakan untuk memastikan bahwa kedua file tersebut telah berhasil dibuat di dalam direktori server.</p>

Menjalankan Server gRPC
```python
python server.py
```

Keluaran yang diharapkan:

<img width="463" height="68" alt="14_2 1" src="https://github.com/user-attachments/assets/f7331fb4-f13c-446e-91d6-eaa5662fd006" />

#### Pembahasan

<p align="justify">Pada langkah ini server gRPC dijalankan menggunakan perintah python server.py. Jika berhasil, terminal menampilkan pesan Server started. Listening on port 50051... yang menandakan bahwa server telah aktif dan siap menerima permintaan komunikasi dari client melalui port 50051.</p>


### 2.2 gRPC Client
Membuat Virtual Environment pada Client
```python
cd /d "D:\Kuliah Mexi\SEMESTER 3\PRAKTIKUM SISTEM TERDISTRIBUSI DAN TERDESENTRALISASI\modul-08\src\grpc\client"
uv venv
```

<img width="468" height="121" alt="15" src="https://github.com/user-attachments/assets/a53cbcda-9594-4a68-8668-ae749acf3bee" />

#### Pembahasan

<p align="justify">Pada langkah ini dilakukan pembuatan virtual environment pada direktori client menggunakan perintah uv venv. Proses ini menggunakan Python versi 3.14.8 dan berhasil membuat folder .venv sebagai lingkungan kerja terpisah untuk mengelola dependensi yang dibutuhkan oleh program client gRPC.</p>

Menginstal Dependensi pada Client gRPC
```python
.venv\Scripts\activate
uv pip install -r requirements.txt
```

<img width="466" height="276" alt="16" src="https://github.com/user-attachments/assets/7cdac18c-a4ea-41ba-8d63-7e252458ec30" />

#### Pembahasan

<p align="justify">Pada langkah ini dilakukan instalasi seluruh dependensi yang dibutuhkan oleh program client menggunakan perintah uv pip install -r requirements.txt. Proses instalasi berhasil memasang empat paket, yaitu grpcio, grpcio-tools, protobuf, dan typing-extensions. Paket tersebut diperlukan untuk mendukung komunikasi gRPC serta pengolahan data menggunakan Protocol Buffers.</p>

Menjalankan Program Client gRPC
```python
python -m grpc_tools.protoc -I. --python_out=. --grpc_python_out=. service.proto
python client.py
```

<img width="473" height="262" alt="17_2 2" src="https://github.com/user-attachments/assets/c355b438-496b-40a8-86fc-609111a94b4e" />

#### Pembahasan

<p align="justify">Pada langkah ini dilakukan proses generate file Python dari service.proto, kemudian program client dijalankan menggunakan perintah python client.py. Hasil eksekusi menunjukkan bahwa client berhasil mengambil dan menampilkan data karyawan, seperti ID, kode departemen, NPP, nama, status aktif, dan gaji. Selain itu, muncul pesan StatusCode.NOT_FOUND – User not found yang menunjukkan bahwa data pengguna yang diminta tidak ditemukan oleh server.</p>


---
# KESIMPULAN
<p align="justify">Berdasarkan praktikum yang telah dilakukan, server GraphQL berhasil dibangun menggunakan Strawberry dan mampu mengambil data dari database SQLite, lalu melayaninya melalui satu endpoint. Data tersebut dapat diakses baik melalui GraphQL Explorer maupun melalui script client berbasis gql, dan client hanya menerima field yang dituliskan pada query. Pada bagian gRPC, server dan client berhasil berkomunikasi menggunakan stub hasil kompilasi service.proto. Praktikum ini menunjukkan bahwa file proto di sisi server dan client harus identik, dan bahwa permintaan terhadap id yang tidak ada ditangani dengan baik karena server mengembalikan StatusCode.NOT_FOUND. Kedua pendekatan sama-sama melayani data dari sumber yang sama, tetapi dengan karakter yang berbeda: GraphQL lebih fleksibel karena client menentukan sendiri data yang diminta, sedangkan gRPC lebih ketat karena kontrak layanan dan tipe datanya ditetapkan lebih dulu dalam file proto. Selain itu, penggunaan satu virtual environment untuk setiap direktori membuat dependensi tiap bagian terpisah dengan rapi, dengan catatan environment harus diaktifkan terlebih dahulu sebelum paket dipasang atau program dijalankan.</p>

---
# REFERENSI
- Astral. (2024). uv: An extremely fast Python package and project manager. https://docs.astral.sh/uv/
- GraphQL Foundation. (2021). GraphQL specification. https://spec.graphql.org/
- gRPC Authors. (2024). Introduction to gRPC. https://grpc.io/docs/what-is-grpc/introduction/
- Newman, S. (2021). Building microservices: Designing fine-grained systems (2nd ed.). O'Reilly Media.
- Ramírez, S. (2024). SQLModel documentation. https://sqlmodel.tiangolo.com/
- Scandiweb. What is GraphQL API and how does it work? https://scandiweb.com/blog/what-is-graphql-api-how-does-it-work/
- Strawberry GraphQL. Strawberry documentation. https://strawberry.rocks/
- gql. GraphQL client for Python. https://github.com/graphql-python/gql






