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
<p align="justify">Microservices. Microservices adalah arsitektur yang memecah perangkat lunak menjadi beberapa layanan kecil yang berdiri sendiri dan berkomunikasi lewat jaringan. Frontend (UI/UX) menjadi titik interaksi dengan pengguna, lalu meminta layanan ke backend yang berupa service. Layanan seperti itu umumnya dibuat dengan REST API, GraphQL, atau gRPC (Newman, 2021).</p>

<p align="justify">GraphQL. GraphQL adalah spesifikasi query language untuk API di sisi server. Berbeda dengan REST yang mengandalkan banyak endpoint dengan bentuk respons tetap, GraphQL biasanya memakai satu endpoint, dan client menentukan sendiri field apa yang ingin diambil. Karena itu respons hanya berisi data yang diminta (GraphQL Foundation, 2021). Pada praktikum ini server dibuat dengan Strawberry, pustaka Python yang mendefinisikan skema lewat anotasi tipe, sedangkan client memakai pustaka gql.</p>

<p align="justify">gRPC dan Protocol Buffers. gRPC (gRPC Remote Procedure Calls) adalah mekanisme komunikasi antara dua node yang memakai Protocol Buffers sebagai format serialisasi data. Struktur pesan dan layanan didefinisikan dalam file .proto, lalu dikompilasi menjadi stub yang dipakai server maupun client. Karena itu file proto dan hasil kompilasi di kedua sisi harus sama (gRPC Authors, 2024). Komunikasi berjalan di atas HTTP/2, dan kegagalan dilaporkan dengan kode status seperti NOT_FOUND.</p>

<p align="justify">SQLite dan SQLModel. SQLite adalah database relasional yang disimpan dalam satu file. SQLModel dipakai untuk memetakan tabel ke kelas Python sehingga data bisa dibaca lewat select tanpa menulis SQL manual (Ramírez, 2024).</p>

<p align="justify">uv dan virtual environment. uv adalah pengelola paket dan versi Python. Virtual environment memisahkan dependensi tiap direktori kerja supaya paket antarproyek tidak saling bentrok (Astral, 2024).</p>

---
#  PEMBAHASAN PRAKTIKUM
## 0. Persiapan
### 0.1 Pin Python dengan uv
```python
cd D:\Kuliah Mexi\SEMESTER 3\PRAKTIKUM SISTEM TERDISTRIBUSI DAN TERDESENTRALISASI\modul-08
uv python list
```
<img width="817" height="434" alt="01" src="https://github.com/user-attachments/assets/b10c01ba-abcb-44e5-8e34-e602a146dc4c" />

#### Pembahasan

```python
uv python pin 3.14 --managed-python
type .python-version
```

<img width="475" height="38" alt="02" src="https://github.com/user-attachments/assets/2e3babb8-1925-4dfa-ac47-34fcbbca4893" />

<img width="482" height="37" alt="03_Persiapan" src="https://github.com/user-attachments/assets/58b99d4a-5278-45d9-9083-6980e06e0b3c" />

#### Pembahasan


## 1. GraphQL
### 1.1 GraphQL Server

```python
cd /d "D:\Kuliah Mexi\SEMESTER 3\PRAKTIKUM SISTEM TERDISTRIBUSI DAN TERDESENTRALISASI\modul-08\src\graphql\server"
```

```python
uv venv
.venv\Scripts\activate
```

<img width="758" height="74" alt="04" src="https://github.com/user-attachments/assets/2a0edc44-1f2b-4dd6-bf7d-7e5bc5f8e9a6" />

#### Pembahasan

```python
uv pip install -r requirements.txt
```
<img width="959" height="293" alt="05" src="https://github.com/user-attachments/assets/f99bccf3-2add-47da-8b59-8a38fbdca209" />

#### Pembahasan


```python
strawberry dev graphql-server
```

<img width="953" height="411" alt="06" src="https://github.com/user-attachments/assets/eb258a08-6635-4e27-9459-2bf005d79e58" />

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

### 1.2 GraphQL Client

```python
cd /d "D:\Kuliah Mexi\SEMESTER 3\PRAKTIKUM SISTEM TERDISTRIBUSI DAN TERDESENTRALISASI\modul-08\src\graphql\client"
uv venv
```

<img width="923" height="124" alt="08" src="https://github.com/user-attachments/assets/42717ca8-b00f-48c1-87f4-0f7fac29a38f" />

#### Pembahasan

```python
.venv\Scripts\activate
uv pip install -r requirements.txt
```

<img width="948" height="344" alt="09" src="https://github.com/user-attachments/assets/e5ba9579-41e9-4be1-9964-f83c2250a44a" />

#### Pembahasan


```python
python graphql-client.py
```

<img width="946" height="125" alt="10_1 2" src="https://github.com/user-attachments/assets/168efd36-8743-46f6-8e90-ca24a1298eb1" />

#### Pembahasan

## 2. gRPC
### 2.1 gRPC Server

```python
cd /d "D:\Kuliah Mexi\SEMESTER 3\PRAKTIKUM SISTEM TERDISTRIBUSI DAN TERDESENTRALISASI\modul-08\src\grpc\server"
uv venv
```

<img width="479" height="122" alt="11" src="https://github.com/user-attachments/assets/c9753f9e-34a4-4da6-8bb1-86935fa66d77" />

#### Pembahasan

```python
.venv\Scripts\activate
uv pip install -r requirements.txt
```

<img width="472" height="380" alt="12" src="https://github.com/user-attachments/assets/7c127fbd-b200-4834-846b-bd64008ed8bf" />

#### Pembahasan

```python
python -m grpc_tools.protoc -I. --python_out=. --grpc_python_out=. service.proto
dir service_pb2*
```

<img width="464" height="259" alt="13" src="https://github.com/user-attachments/assets/33774200-f446-48b4-9f95-4c05df71a509" />

#### Pembahasan

Jalankan server:
```python
python server.py
```

Keluaran yang diharapkan:

<img width="463" height="68" alt="14_2 1" src="https://github.com/user-attachments/assets/f7331fb4-f13c-446e-91d6-eaa5662fd006" />

#### Pembahasan


### 2.2 gRPC Client

```python
cd /d "D:\Kuliah Mexi\SEMESTER 3\PRAKTIKUM SISTEM TERDISTRIBUSI DAN TERDESENTRALISASI\modul-08\src\grpc\client"
uv venv
```

<img width="468" height="121" alt="15" src="https://github.com/user-attachments/assets/a53cbcda-9594-4a68-8668-ae749acf3bee" />

#### Pembahasan

```python
.venv\Scripts\activate
uv pip install -r requirements.txt
```

<img width="466" height="276" alt="16" src="https://github.com/user-attachments/assets/7cdac18c-a4ea-41ba-8d63-7e252458ec30" />

#### Pembahasan

```python
python -m grpc_tools.protoc -I. --python_out=. --grpc_python_out=. service.proto
python client.py
```

<img width="473" height="262" alt="17_2 2" src="https://github.com/user-attachments/assets/c355b438-496b-40a8-86fc-609111a94b4e" />

#### Pembahasan


---
# TUGAS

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






