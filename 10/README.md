# Praktikum Minggu MODUL 10 - Data Terdistribusi


| | |
| --- | --- |
| **Mata Kuliah** | Praktikum Sistem Terdistribusi dan Terdesentralisasi | 
| **Topik** | Data Terdistribusi |
| **Nama** | Yesaya Mexi Dasalaku |
| **NIM** | 255410029 | 
| **Kelas** | IF-1 |

---

#  TUJUAN PRAKTIKUM

---
#  DASAR TEORI
<p align="justify">

---
#  PEMBAHASAN PRAKTIKUM
## 0. Pengantar
<img width="869" height="425" alt="00" src="https://github.com/user-attachments/assets/80fb6938-21fb-4613-b6d9-de81535d79bf" />

#### Pembahasan

<img width="959" height="233" alt="0" src="https://github.com/user-attachments/assets/3a233ead-5648-4945-bd55-a510bdfadcb4" />

#### Pembahasan


## 1. Instalasi

```python
docker pull yugabytedb/yugabyte:2025.2.3.0-b149
docker network create yb-net
```
<img width="467" height="149" alt="01" src="https://github.com/user-attachments/assets/2db337ec-b3d5-472e-806b-9c702066db8f" />

#### Pembahasan

<p align="justify">Gambar ini menampilkan hasil dua perintah tadi: docker pull menunjukkan "Image is up to date" (image YugabyteDB 2025.2.3.0-b149 sudah tersedia di komputermu), dan docker network create yb-net menampilkan ID jaringan, tanda yb-net berhasil dibuat. Untuk laporan, gambar ini cocok dijadikan bukti tahap instalasi. Kalau ingin dilengkapi, tambahkan juga screenshot docker run untuk yb-node1 dan docker ps yang menunjukkan statusnya Up.</p>

## 2. Buat Kluster
#### Node 1
```python
docker run -d --name yb-node1 --net yb-net -p 15433:15433 -p 5433:5433 -p 7000:7000 -p 9000:9000 -p 9042:9042 yugabytedb/yugabyte:2025.2.3.0-b149 bin/yugabyted start --background=false --base_dir=/home/yugabyte/var/node1 --advertise_address=yb-node1 --cloud_location=aws.us-east-2.us-east-2a
```

```python
7accc4a8b2142e067a8e8b916ee4bca6749fd540e75519fa2a94bae6462575a7
```
#### Pembahasan

<p align="justify">Node pertama berhasil dijalankan. Kode panjang di bawah perintah adalah ID container yb-node1, tanda bahwa container sudah berjalan di latar belakang (-d) dan terhubung ke jaringan yb-net. Opsi --advertise_address=yb-node1 membuat node lain bisa menemukannya lewat nama, sedangkan --cloud_location menandai lokasi (zona) node ini untuk keperluan replikasi antar zona. Sebelum lanjut, tunggu sekitar 30 detik lalu cek dengan docker ps atau docker logs yb-node1 sampai node benar-benar siap. Setelah itu, jalankan node kedua dengan --join=yb-node1, dan beri lokasi zona yang berbeda (misalnya us-east-2b) agar cluster tersebar di beberapa zona.</p>

#### Node 2

```python
docker run -d --name yb-node2 --net yb-net yugabytedb/yugabyte:2025.2.3.0-b149 bin/yugabyted start --background=false --base_dir=/home/yugabyte/var/node2 --advertise_address=yb-node2 --cloud_location=aws.us-east-2.us-east-2b --join=yb-node1
```

```python
389fad79ddf8fa8c6020cdfadac05e6ada40eb51abdd1fb44c6971bd0a7d47cf
```

#### Pembahasan

<p align="justify">Node kedua berhasil dijalankan. Kode panjang di bawah perintah adalah ID container yb-node2. Opsi --join=yb-node1 membuatnya bergabung ke cluster yang dibuat node pertama, dan --cloud_location=...us-east-2b menempatkannya di zona berbeda dari node 1. Perintah ini tidak memakai -p karena port-nya sudah dipakai yb-node1, jadi node 2 hanya bisa diakses lewat jaringan yb-net. Tunggu sekitar 30 detik, cek dengan docker ps, lalu jalankan node ketiga dengan pola yang sama (yb-node3, --base_dir=/home/yugabyte/var/node3, lokasi us-east-2c, --join=yb-node1).</p>

#### Node 3

```python
docker run -d --name yb-node3 --net yb-net yugabytedb/yugabyte:2025.2.3.0-b149 bin/yugabyted start --background=false --base_dir=/home/yugabyte/var/node3 --advertise_address=yb-node3 --cloud_location=aws.us-east-2.us-east-2c --join=yb-node1
```

```python
e759c9d3a5ec0fa0cffee719c4006fa9a1cb68b150ca692651e8df285e4516b5
```

#### Pembahasan
<p align="justify">Node ketiga (yb-node3) sudah berhasil dijalankan, jadi sekarang ada tiga container, yaitu yb-node1, yb-node2, dan yb-node3, yang aktif di jaringan yb-net. Kode panjang di bawah perintah itu adalah ID container-nya. Node ini bergabung ke cluster lewat opsi --join=yb-node1 dan ditempatkan di zona us-east-2c, sehingga cluster kini tersebar di tiga zona berbeda (2a, 2b, dan 2c). Tunggu sekitar 30 detik, lalu cek dengan docker ps apakah ketiganya berstatus Up. Kalau mau memastikan cluster sudah terbentuk, buka dashboard di http://localhost:15433 dan lihat apakah ada tiga node di halaman Nodes.</p>

### Cek Status Node

```python
docker exec yb-node1 bin/yugabyted status --base_dir=/home/yugabyte/var/node1
docker exec yb-node2 bin/yugabyted status --base_dir=/home/yugabyte/var/node2
docker exec yb-node3 bin/yugabyted status --base_dir=/home/yugabyte/var/node3
```

#### Node 1

<img width="738" height="242" alt="02" src="https://github.com/user-attachments/assets/f71df1b4-d835-4e51-9aa4-a6e017614cfe" />

#### Pembahasan
<p align="justify">Cluster sudah terbentuk dengan baik. Status node 1 menunjukkan Running, YSQL Ready, dan Replication Factor: 3, artinya data direplikasi ke tiga node sehingga ketiga node sudah bergabung. Dari tampilan ini juga terlihat cara akses ke database: lewat shell dengan bin/ysqlsh -h yb-node1 -U yugabyte -d yugabyte, atau lewat dashboard di http://localhost:15433 dari browser Windows (alamat yb-node1:15433 di output hanya berlaku di dalam jaringan Docker). Data dan log node 1 tersimpan di /home/yugabyte/var/node1/data dan /logs, sedangkan Universe UUID adalah ID unik cluster ini. Untuk laporan, screenshot ini cocok sebagai bukti bahwa node 1 aktif dan cluster berjalan dengan replikasi 3.</p>

#### Node 2

<img width="731" height="234" alt="03_Cek Status_Node 2" src="https://github.com/user-attachments/assets/4782ce78-29b8-449b-a3fa-b9b6e03e956a" />

#### Pembahasan
<p align="justify">Node 2 juga berstatus Running dengan YSQL Ready dan Replication Factor: 3. Yang paling penting, Universe UUID-nya sama persis dengan node 1 (8328b70f-2369-466d-917c-a8f18ea9157a), jadi node 2 memang sudah bergabung ke cluster yang sama, bukan membuat cluster sendiri. Perbedaannya hanya pada alamat dan folder, yaitu yb-node2 dan /home/yugabyte/var/node2. Screenshot ini bisa dipakai di laporan sebagai bukti node 2 aktif dan satu cluster dengan node 1. Lanjutkan dengan mengecek node 3 memakai pola perintah yang sama, lalu pastikan UUID-nya juga identik.</p>

#### Node 3

<img width="733" height="233" alt="04_Cek Status_Node 3" src="https://github.com/user-attachments/assets/9f886bbd-60d8-48f7-80a5-2cee2b05d5a9" />

#### Pembahasan
<p align="justify">Node 3 juga berstatus Running dengan YSQL Ready dan Replication Factor: 3, dan Universe UUID-nya (8328b70f-2369-466d-917c-a8f18ea9157a) sama persis dengan node 1 dan node 2. Artinya ketiga node sudah tergabung dalam satu cluster yang sama, bukan tiga cluster terpisah. Yang berbeda hanya alamat dan folder datanya, yaitu yb-node3 dan /home/yugabyte/var/node3. Screenshot ini bisa dipakai di laporan sebagai bukti node 3 aktif dan satu cluster dengan dua node lainnya. Langkah berikutnya, kamu bisa masuk ke shell SQL dengan docker exec -it yb-node1 bin/ysqlsh -h yb-node1 untuk mulai membuat tabel atau menguji replikasi.</p>

### Data placement
Atur data_placement dengan penempatan utama di node 1:

```python
docker exec yb-node1 bin/yugabyted configure data_placement --base_dir=/home/yugabyte/var/node1 --fault_tolerance=zone
```

<img width="920" height="126" alt="05" src="https://github.com/user-attachments/assets/daaaafdc-490a-4935-a79d-3de47be9c683" />

#### Pembahasan
<p align="justify">Konfigurasi data placement berhasil. Perintah configure data_placement --fault_tolerance=zone mengatur agar replika data disebar ke zona yang berbeda (us-east-2a, 2b, dan 2c), dan status Configuration successful menandakan pengaturannya sudah diterapkan. Baris Fault Tolerance menunjukkan bahwa cluster sekarang tahan terhadap kegagalan 1 zona: kalau satu zona mati, dua replika lain masih tersedia sehingga data tetap aman dan bisa diakses. Ini sejalan dengan Replication Factor 3 dan tiga node di tiga zona yang sudah kamu buat. Screenshot ini cocok dijadikan bukti pada tahap konfigurasi toleransi kegagalan di laporan.</p>

Membuka UI web : http://localhost:15433

<img width="957" height="452" alt="06_UI web" src="https://github.com/user-attachments/assets/b3f9c100-0fba-477f-9c10-aa296622ad99" />

#### Pembahasan
<p align="justify">Dashboard di localhost:15433 menunjukkan cluster berjalan normal: ada 3 node total dan ketiganya Running (0 down, 0 bootstrapping), dengan Fault Tolerance di level Availability Zone dan Replication Factor 3, sesuai konfigurasi data placement tadi. Versi database tercatat v2025.2.3.0, dan ada 13 tablet dengan 0 under-replicated serta 0 unavailable, artinya semua data sudah terreplikasi penuh. Penggunaan vCPU juga terbagi rata di yb-node1 (us-east-2a), yb-node2 (us-east-2b), dan yb-node3 (us-east-2c). Peringatan kuning "Insecure cluster" dan Encryption/Authentication None itu wajar, karena cluster ini dijalankan tanpa keamanan untuk keperluan belajar, jadi tidak perlu dikhawatirkan. Total vCPU, memori, dan disk yang tampil (24 vCPU, 3020 GB) adalah kapasitas komputer host, bukan alokasi khusus untuk cluster. Screenshot ini cocok sebagai bukti akhir bahwa cluster tiga node berjalan dan dapat diakses lewat UI web.</p>

## 3. Sharding

```python
docker exec -it yb-node1 bin/ysqlsh -h yb-node1 -U yugabyte -d yugabyte
```

<img width="574" height="50" alt="07" src="https://github.com/user-attachments/assets/d8f328d4-4b54-4acf-b30e-006bad7c4265" />

#### Pembahasan
<p align="justify">
---

Di dalam ysqlsh, jalankan kode dibawah ini:

```python
\timing on

CREATE TABLE user_range (id INT, name VARCHAR(50), PRIMARY KEY(id ASC));
INSERT INTO user_range VALUES (1,'user range 1'),(2,'user range 2'),(3,'user range 3'),(4,'user range 4'),(5,'user range 5'),(6,'user range 6');
SELECT * FROM user_range;

CREATE TABLE users (user_id INT, username VARCHAR, PRIMARY KEY (user_id ASC)) SPLIT AT VALUES ((3), (6), (9));
INSERT INTO users VALUES (1,'user 1'),(2,'user 2'),(3,'user 3'),(4,'user 4'),(5,'user 5'),(6,'user 6');

SELECT * FROM yb_table_properties('user_range'::regclass);
SELECT * FROM yb_table_properties('users'::regclass);

EXPLAIN (ANALYZE, DIST, COSTS OFF) SELECT * FROM user_range;
EXPLAIN (ANALYZE, DIST, COSTS OFF) SELECT * FROM user_range WHERE id=1;
EXPLAIN (ANALYZE, DIST, COSTS OFF) SELECT * FROM user_range WHERE id > 2 AND id < 6;

CREATE TABLE user_hash (id INT, name VARCHAR, PRIMARY KEY(id HASH));
INSERT INTO user_hash VALUES (1,'user hash 1'),(2,'user hash 2'),(3,'user hash 3'),(4,'user hash 4'),(5,'user hash 5'),(6,'user hash 6');
SELECT * FROM user_hash;

EXPLAIN (ANALYZE, DIST, COSTS OFF) SELECT * FROM user_hash;
EXPLAIN (ANALYZE, DIST, COSTS OFF) SELECT * FROM user_hash WHERE id=1;
EXPLAIN (ANALYZE, DIST, COSTS OFF) SELECT * FROM user_hash WHERE id>2 AND id<6;

\q
```
<img width="951" height="292" alt="08" src="https://github.com/user-attachments/assets/a22553a5-a3ae-472e-a627-139467b0bb9f" />

#### Pembahasan
<p align="justify">

---

<img width="792" height="380" alt="09" src="https://github.com/user-attachments/assets/f21038e4-e5bd-464a-b3d6-d2ffb45ae61d" />

#### Pembahasan
<p align="justify">
---

<img width="534" height="364" alt="10" src="https://github.com/user-attachments/assets/6fb45c95-9f19-43c7-a1d7-9d5f39709f8a" />

#### Pembahasan
<p align="justify">
---

<img width="602" height="377" alt="11" src="https://github.com/user-attachments/assets/0ba2ccc5-38c2-4a8e-b894-7670dbe7b67f" />

#### Pembahasan
<p align="justify">
---

<img width="643" height="380" alt="12" src="https://github.com/user-attachments/assets/18b0d1fd-f9d9-48a9-90d6-a800ff59828e" />

#### Pembahasan
<p align="justify">
---

<img width="936" height="262" alt="13" src="https://github.com/user-attachments/assets/4f0c0629-0511-481e-9ec8-55e93d4c35bf" />

#### Pembahasan
<p align="justify">
---

<img width="531" height="353" alt="14" src="https://github.com/user-attachments/assets/4e936159-39f8-4428-98f7-4b00eaedb77d" />

#### Pembahasan
<p align="justify">
---

<img width="575" height="362" alt="15" src="https://github.com/user-attachments/assets/f1c86d47-3191-49b6-bcc7-3bf4a8fa4f76" />

#### Pembahasan
<p align="justify">
---

<img width="605" height="376" alt="16" src="https://github.com/user-attachments/assets/f7c9ec42-1b4b-4022-902b-3074854de311" />

#### Pembahasan
<p align="justify">



## 4. Shutdown YugabyteDB

Untuk men-shutdown YugabyteDB, gunakan kode ini:

```python
docker stop yb-node3 yb-node2 yb-node1
docker ps -a
```

<img width="956" height="227" alt="17_shutdown" src="https://github.com/user-attachments/assets/7b3d23bf-b08e-4bc5-a81a-b8099d664bfe" />

#### Pembahasan
<p align="justify">
---

# TUGAS

Link sertifikat:

https://github.com/mexidasalaku-art/My_Certificate/tree/main/Sertifikat

---
# KESIMPULAN
<p align="justify">
---
# REFERENSI






