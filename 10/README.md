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
- Mengenal konsep data terdistribusi dan basis data terdistribusi sebagai bagian dari sistem terdistribusi.
- Memasang dan menjalankan YugabyteDB menggunakan Docker di Windows.
- Membuat kluster tiga node yang replikanya disebar ke beberapa zona agar tahan terhadap kegagalan zona.
- Mempelajari cara kerja sharding dan tablet, serta perbedaan antara range sharding dan hash sharding.
- Menilai dampak penyebaran data terhadap eksekusi kueri dengan membaca hasil EXPLAIN.

---
#  DASAR TEORI
#### Data Terdistribusi
<p align="justify">
Data terdistribusi berarti data ditempatkan di beberapa komputer yang saling terhubung lewat jaringan, tetapi bagi pengguna tampak seperti satu sistem. Dengan cara ini, sistem bisa tumbuh lebih besar, tetap tersedia, dan tidak lumpuh hanya karena satu mesin bermasalah. Kesulitannya ada pada menjaga data tetap konsisten, mengelola salinan data, dan mengoordinasikan antar-node.</p>

#### Basis Data Terdistribusi
<p align="justify">Basis data terdistribusi menyimpan data di beberapa lokasi fisik, tetapi semuanya diatur oleh satu sistem manajemen basis data. Ciri utamanya adalah data dipecah (sharding), disalin (replikasi), lokasinya tidak perlu diketahui pengguna, dan layanan tetap berjalan ketika sebagian node mati. Özsu dan Valduriez (2020) menekankan bahwa perancangannya harus menimbang kemandirian tiap lokasi, konsistensi data, dan biaya komunikasi antar-node.</p>

#### YugabyteDB dan Arsitekturnya
<p align="justify">YugabyteDB adalah basis data SQL terdistribusi berlisensi open source. Lapisan YSQL-nya kompatibel dengan PostgreSQL dan lapisan YCQL-nya kompatibel dengan Cassandra. Arsitekturnya terdiri dari dua lapisan, yaitu query layer yang menerima kueri dan storage layer yang menyimpan data, dan keduanya berjalan di setiap node. Penyimpanan datanya bernama DocDB, yang mereplikasi data dengan protokol Raft. Kluster dibuat dan dipantau memakai alat bantu yugabyted.</p>

#### Node dan Kluster
<p align="justify">Node adalah satu server (atau container) yang menjalankan proses YugabyteDB dengan direktori data sendiri. Kluster adalah gabungan beberapa node yang bekerja sebagai satu sistem, berbagi metadata, dan saling menyimpan replika data. Node pertama menjadi pembuka kluster, lalu node lain masuk dengan opsi --join yang menunjuk ke node pertama.</p>

#### Sharding dan Tablet
<p align="justify">Sharding memecah sebuah tabel menjadi potongan-potongan kecil yang disebut tablet, lalu menyebarkannya ke berbagai node. Letak sebuah baris ditentukan oleh primary key-nya, sehingga database bisa langsung menuju tablet yang tepat tanpa membaca seluruh tabel. Tablet juga merupakan unit yang dipindahkan antar-node saat beban diseimbangkan. Satu tabel bisa terdiri dari satu tablet atau lebih, dan jumlahnya bisa dicek dengan yb_table_properties() atau lewat dashboard.</p>

#### Range Sharding dan Hash Sharding
<p align="justify">Pada range sharding, baris dikelompokkan menurut rentang nilai primary key, sehingga data tetap tersimpan berurutan. Pada hash sharding, primary key lebih dulu diubah menjadi nilai hash, sehingga data tersebar merata tetapi urutan aslinya hilang. Range sharding unggul untuk pencarian rentang, sedangkan hash sharding unggul untuk pencarian satu nilai dan pemerataan beban.</p>

#### Distribusi Data dan Performa Kueri
<p align="justify">Cara data disebar menentukan berapa banyak tablet yang harus dibuka saat kueri berjalan. Pencarian satu nilai cukup menyentuh satu tablet, pencarian rentang hanya menyentuh tablet yang mencakup rentang itu, dan kueri tanpa filter harus menyentuh semua tablet. Oleh sebab itu, jenis sharding dan primary key perlu dipilih sesuai pola kueri yang paling sering dipakai.</p>

---
#  PEMBAHASAN PRAKTIKUM
## 0. Pengantar
<img width="869" height="425" alt="00" src="https://github.com/user-attachments/assets/80fb6938-21fb-4613-b6d9-de81535d79bf" />

#### Pembahasan
<p align="justify">Halaman "Get started" di situs YugabyteDB ini menjadi titik awal praktikum. Opsi Docker dipilih (kotaknya ter-highlight) karena instalasi di Windows berjalan lewat container. Bagian "DB Server" di bawahnya berisi perintah docker pull untuk mengunduh image dan docker run untuk menjalankannya, dengan port 7000, 9000, 15433, 5433, dan 9042 yang dibuka ke komputer host. Dropdown di kanan atas masih menampilkan versi V2026.1 (STS), sedangkan praktikum ini memakai versi LTS 2025.2.3.0-b149. Kalau laporanmu menyebut LTS, ganti dropdown ke LTS lalu ambil ulang screenshot-nya supaya sesuai.</p>

<img width="959" height="233" alt="0" src="https://github.com/user-attachments/assets/3a233ead-5648-4945-bd55-a510bdfadcb4" />

#### Pembahasan
<p align="justify">Image YugabyteDB LTS 2025.2.3.0-b149 diunduh lewat docker pull, dan statusnya Image is up to date, artinya image sudah ada di komputermu. Perintah docker run lalu menjalankan satu container bernama yugabyte dengan membuka port 7000, 9000, 15433, 5433, dan 9042, dan kode panjang di bawahnya adalah ID container tersebut. Hasil docker ps menunjukkan container itu berstatus Up 20 seconds, dengan semua port terpetakan ke komputer host. Ini pengujian instalasi awal dengan satu node, sebelum kluster tiga node (yb-node1, yb-node2, yb-node3) dibuat pada tahap berikutnya. Container yugabyte memakai port yang sama dengan yb-node1, jadi sebelum menjalankan yb-node1 container ini harus dihentikan dengan docker stop yugabyte, atau sebaiknya dihapus dengan docker rm yugabyte.</p>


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
<p align="justify">Setelah menjalankan perintah tersebut, kamu berhasil masuk ke shell SQL YugabyteDB lewat ysqlsh pada yb-node1, memakai user yugabyte dan database yugabyte. Versi yang muncul adalah 15.12-YB-2025.2.3.0-b0, artinya YSQL di YugabyteDB ini kompatibel dengan PostgreSQL 15. Pesan Type "help" for help. menandakan shell sudah siap dipakai, jadi kamu bisa langsung mengetik perintah SQL, misalnya membuat tabel atau menguji replikasi data.</p>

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
<p align="justify">Tabel user_range dibuat dengan primary key id yang diurutkan ASC, sehingga data disimpan dan dipartisi berdasarkan rentang nilai id (range sharding). Sebelumnya \timing on diaktifkan agar waktu eksekusi tiap perintah tampil. Pembuatan tabel memakan waktu sekitar 1,2 detik, sedangkan INSERT enam baris selesai dalam 34,9 ms (INSERT 0 6 menandakan 6 baris berhasil masuk). Perintah SELECT * FROM user_range menampilkan keenam baris, user range 1 sampai user range 6, dalam 19,6 ms.</p>

---

<img width="792" height="380" alt="09" src="https://github.com/user-attachments/assets/f21038e4-e5bd-464a-b3d6-d2ffb45ae61d" />

#### Pembahasan
<p align="justify">Tabel users dibuat dengan SPLIT AT VALUES ((3), (6), (9)), yang memecah data secara manual pada nilai user_id 3, 6, dan 9 sehingga terbentuk empat rentang: di bawah 3, 3 sampai 5, 6 sampai 8, dan 9 ke atas. Pembuatan tabel selesai dalam 933,9 ms, lalu INSERT enam baris berhasil dalam 23 ms. Fungsi yb_table_properties kemudian dipakai untuk membandingkan kedua tabel: user_range hanya punya 1 tablet karena dibuat tanpa pemecahan awal, sedangkan users punya 4 tablet sesuai titik split yang ditentukan. Kolom num_hash_key_columns bernilai 0 pada keduanya, tanda bahwa keduanya memakai range sharding, bukan hash. Nilai is_colocated bernilai f (false), artinya tabel tidak digabung dalam satu tablet bersama tabel lain.</p>

---

<img width="534" height="364" alt="10" src="https://github.com/user-attachments/assets/6fb45c95-9f19-43c7-a1d7-9d5f39709f8a" />

#### Pembahasan
<p align="justify">Perintah EXPLAIN (ANALYZE, DIST, COSTS OFF) dipakai untuk melihat rencana eksekusi query beserta statistik distribusinya. Hasilnya menunjukkan Seq Scan on user_range yang membaca 6 baris (rows=6) dengan waktu aktual sekitar 1,34 ms. Karena tabel user_range hanya punya 1 tablet, pembacaan cukup dilakukan dengan 1 permintaan ke storage (Storage Table Read Requests: 1, Read Ops: 1) dan memindai 6 baris, dengan waktu baca storage 1,166 ms. Waktu perencanaan hanya 0,068 ms dan total eksekusi 1,755 ms, sedangkan penggunaan memori puncak sebesar 64 kB. Seluruh nilai Catalog Read, Storage Write, dan Flush bernilai 0, tanda query ini murni membaca data tanpa menulis apa pun.</p>

---

<img width="602" height="377" alt="11" src="https://github.com/user-attachments/assets/0ba2ccc5-38c2-4a8e-b894-7670dbe7b67f" />

#### Pembahasan
<p align="justify">Query SELECT * FROM user_range WHERE id=1 dianalisis dengan EXPLAIN (ANALYZE, DIST, COSTS OFF), dan rencana eksekusinya berubah dari Seq Scan pada gambar sebelumnya menjadi Index Scan using user_range_pkey dengan kondisi id = 1. Artinya database langsung menuju baris yang dicari lewat primary key, sehingga hanya 1 baris yang dipindai (Rows Scanned: 1), bukan seluruh 6 baris. Pembacaan storage tetap 1 permintaan dengan waktu 1,190 ms, dan eksekusi query selesai dalam 1,651 ms. Waktu perencanaan lebih besar (2,189 ms) karena ada 4 Catalog Read Requests yang memakan 5,601 ms untuk memuat metadata tabel dan indeks, yang wajar terjadi pada query pertama ke tabel tersebut. Semua nilai write dan flush bernilai 0, tanda query ini hanya membaca data.</p>

---

<img width="643" height="380" alt="12" src="https://github.com/user-attachments/assets/18b0d1fd-f9d9-48a9-90d6-a800ff59828e" />

#### Pembahasan
<p align="justify">Query SELECT * FROM user_range WHERE id > 2 AND id < 6 memakai Index Scan using user_range_pkey dengan kondisi (id > 2) AND (id < 6), sehingga database hanya menelusuri rentang id 3 sampai 5 dan memindai 3 baris (rows=3), bukan seluruh isi tabel. Ini keuntungan range sharding: data yang bersebelahan tersimpan berurutan, jadi query rentang cukup 1 permintaan ke storage (Read Requests: 1) dengan waktu baca 1,154 ms. Waktu perencanaan 2,536 ms dan eksekusi 1,479 ms. Angka Catalog Read Requests yang naik menjadi 7 (10,308 ms) berasal dari pemuatan metadata, bukan dari pembacaan datanya, dan ini yang membuat total Storage Execution Time terlihat lebih besar (11,462 ms). Semua nilai write dan flush bernilai 0, tanda query hanya membaca data.</p>
  
---

<img width="936" height="262" alt="13" src="https://github.com/user-attachments/assets/4f0c0629-0511-481e-9ec8-55e93d4c35bf" />

#### Pembahasan
<p align="justify">Tabel user_hash dibuat dengan PRIMARY KEY(id HASH), sehingga baris disebar ke tablet berdasarkan hasil fungsi hash dari id, bukan berdasarkan urutan nilainya. Pembuatan tabel selesai dalam 565,7 ms, lalu INSERT enam baris berhasil dalam 22,9 ms (INSERT 0 6). Perintah SELECT * FROM user_hash menampilkan urutan baris yang acak (5, 1, 6, 4, 2, 3), berbeda dengan user_range yang selalu tampil urut 1 sampai 6. Inilah ciri khas hash sharding: distribusi data merata ke seluruh tablet dan node, tetapi urutan id tidak dipertahankan sehingga query rentang menjadi kurang efisien. Waktu SELECT tercatat 14,9 ms.</p>

---

<img width="531" height="353" alt="14" src="https://github.com/user-attachments/assets/4e936159-39f8-4428-98f7-4b00eaedb77d" />

#### Pembahasan
<p align="justify">
  EXPLAIN (ANALYZE, DIST, COSTS OFF) SELECT * FROM user_hash menghasilkan Seq Scan on user_hash yang membaca seluruh 6 baris (rows=6) dengan waktu aktual sekitar 1,46 ms. Hasilnya hampir sama dengan user_range pada query tanpa filter: 1 permintaan baca ke storage (Storage Table Read Requests: 1) dengan waktu baca 1,256 ms. Waktu perencanaan hanya 0,075 ms dan total eksekusi 1,626 ms, sedangkan Catalog Read Requests bernilai 0 karena metadata tabel sudah tersimpan di cache. Semua nilai write dan flush bernilai 0, tanda query ini hanya membaca data. Karena tabel sekecil ini tidak menampakkan perbedaan performa antara hash dan range, perbedaannya baru terlihat pada query dengan filter, yaitu lookup satu id atau pencarian rentang.</p>
---

<img width="575" height="362" alt="15" src="https://github.com/user-attachments/assets/f1c86d47-3191-49b6-bcc7-3bf4a8fa4f76" />

#### Pembahasan
<p align="justify">Query SELECT * FROM user_hash WHERE id=1 memakai Index Scan using user_hash_pkey dengan kondisi id = 1, jadi database langsung menuju satu baris lewat primary key dan hanya memindai 1 baris (Rows Scanned: 1). Karena id di-hash, nilai id=1 dipetakan ke satu tablet tertentu, sehingga cukup 1 permintaan baca ke storage dengan waktu 1,701 ms. Waktu perencanaan hanya 0,138 ms dan total eksekusi 2,077 ms, sedangkan Catalog Read Requests bernilai 0 karena metadata sudah ada di cache. Ini cara kerja hash sharding yang paling efisien: lookup satu nilai tepat sasaran. Semua nilai write dan flush bernilai 0, tanda query ini hanya membaca data.</p>

---

<img width="605" height="376" alt="16" src="https://github.com/user-attachments/assets/f7c9ec42-1b4b-4022-902b-3074854de311" />

#### Pembahasan
<p align="justify">Query SELECT * FROM user_hash WHERE id>2 AND id<6 memakai Seq Scan on user_hash dengan Storage Filter: ((id > 2) AND (id < 6)), bukan Index Scan seperti pada user_range. Karena id di-hash, baris dengan nilai bersebelahan tersebar acak di tablet, sehingga primary key tidak bisa dipakai untuk menelusuri rentang. Database terpaksa membaca seluruh tabel (Rows Scanned: 6) lalu menyaring hasilnya menjadi 3 baris (rows=3). Waktu eksekusi pun naik menjadi 30,930 ms dengan waktu baca storage 25,586 ms, jauh lebih lambat dibanding query rentang pada user_range yang hanya 1,479 ms. Selisih ini akan makin besar pada tabel yang berisi jutaan baris, dan inilah kelemahan hash sharding untuk query rentang. Semua nilai write dan flush bernilai 0, tanda query hanya membaca data.</p>


## 4. Shutdown YugabyteDB

Untuk men-shutdown YugabyteDB, gunakan kode ini:

```python
docker stop yb-node3 yb-node2 yb-node1
docker ps -a
```

<img width="956" height="227" alt="17_shutdown" src="https://github.com/user-attachments/assets/7b3d23bf-b08e-4bc5-a81a-b8099d664bfe" />

#### Pembahasan
<p align="justify">Perintah docker stop yb-node3 yb-node2 yb-node1 menghentikan ketiga node secara berurutan (node 3, 2, lalu 1), dan nama ketiganya yang tercetak satu per satu menandakan semuanya berhasil dihentikan. Hasil docker ps -a mengonfirmasi hal itu: yb-node1, yb-node2, dan yb-node3 berstatus Exited (137) 7 seconds ago. Kode 137 muncul karena container dihentikan paksa dengan sinyal kill setelah batas waktu berhenti normal terlewati, dan ini umum terjadi pada container YugabyteDB, jadi bukan tanda kerusakan. Dua container lain di daftar (nifty_darwin dan determined_germain) adalah container lama dari project berbeda yang sudah berhenti sejak beberapa minggu lalu, tidak berkaitan dengan cluster ini. Cluster bisa dinyalakan lagi dengan docker start yb-node1 yb-node2 yb-node3, dan data tetap ada selama container tidak dihapus dengan docker rm.</p>

---

# TUGAS

Link sertifikat:

https://github.com/mexidasalaku-art/My_Certificate/tree/main/Sertifikat

---
# KESIMPULAN
<p align="justify">Dari praktikum ini saya belajar cara kerja basis data terdistribusi dengan YugabyteDB. Instalasinya lewat Docker, lalu saya membuat kluster tiga node (yb-node1, yb-node2, yb-node3) di jaringan yb-net dan mengatur data placement dengan fault tolerance zone. Karena ketiga node ada di zona yang berbeda, kluster tetap bisa jalan walaupun satu zona mati. Di pengujian range sharding, tabel dengan primary key ASC menyimpan datanya berurutan, dan dengan SPLIT AT VALUES tabelnya terpecah jadi empat tablet. Hasil EXPLAIN menunjukkan kueri satu id maupun rentang memakai Index Scan, jadi hanya baris yang dibutuhkan yang dibaca. Pada hash sharding, data disebar berdasarkan nilai hash sehingga urutan id tidak terjaga. Pencarian satu id tetap cepat, tetapi kueri rentang jadi Seq Scan yang membaca semua baris dulu baru difilter, dan waktunya jauh lebih lama. Jadi pemilihan jenis sharding dan primary key harus disesuaikan dengan pola kueri: range cocok untuk data berurutan dan pencarian rentang, sedangkan hash cocok kalau yang dipentingkan adalah distribusi data yang merata. Dashboard YugabyteDB juga berguna untuk memantau kondisi node dan tablet selama pengujian.</p>

---
# REFERENSI
1. Corbett, J. C., Dean, J., Epstein, M., Fikes, A., Frost, C., Furman, J. J., ... Woodford, D. (2013). Spanner: Google's globally distributed database. ACM Transactions on Computer Systems, 31(3), Article 8. https://doi.org/10.1145/2491245
2. DeCandia, G., Hastorun, D., Jampani, M., Kakulapati, G., Lakshman, A., Pilchin, A., ... Vogels, W. (2007). Dynamo: Amazon's highly available key-value store. Proceedings of the 21st ACM Symposium on Operating Systems Principles, 205-220. https://doi.org/10.1145/1294261.1294281
3. Ongaro, D., & Ousterhout, J. (2014). In search of an understandable consensus algorithm. Proceedings of the 2014 USENIX Annual Technical Conference, 305-319. https://www.usenix.org/conference/atc14/technical-sessions/presentation/ongaro
4. Pachot, F. (n.d.). How does YugabyteDB's two-layer architecture work? Yugabyte Blog. https://www.yugabyte.com/blog/distributed-sql-yugabytedb-two-layer-architecture/
5. Silberschatz, A., Korth, H. F., & Sudarshan, S. (2019). Database system concepts (7th ed.). McGraw-Hill Education.
6. Yugabyte. (n.d.). Distributed PostgreSQL on a Google Spanner architecture: Storage layer. Yugabyte Blog. https://www.yugabyte.com/blog/distributed-postgresql-on-a-google-spanner-architecture-storage-layer/


 



