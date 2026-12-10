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

#### Node 3

```python
docker run -d --name yb-node3 --net yb-net yugabytedb/yugabyte:2025.2.3.0-b149 bin/yugabyted start --background=false --base_dir=/home/yugabyte/var/node3 --advertise_address=yb-node3 --cloud_location=aws.us-east-2.us-east-2c --join=yb-node1
```

```python
e759c9d3a5ec0fa0cffee719c4006fa9a1cb68b150ca692651e8df285e4516b5
```

#### Pembahasan

### Cek Status Node

```python
docker exec yb-node1 bin/yugabyted status --base_dir=/home/yugabyte/var/node1
docker exec yb-node2 bin/yugabyted status --base_dir=/home/yugabyte/var/node2
docker exec yb-node3 bin/yugabyted status --base_dir=/home/yugabyte/var/node3
```

#### Node 1

<img width="738" height="242" alt="02" src="https://github.com/user-attachments/assets/f71df1b4-d835-4e51-9aa4-a6e017614cfe" />

#### Pembahasan

#### Node 2

<img width="731" height="234" alt="03_Cek Status_Node 2" src="https://github.com/user-attachments/assets/4782ce78-29b8-449b-a3fa-b9b6e03e956a" />

#### Pembahasan

#### Node 3

<img width="733" height="233" alt="04_Cek Status_Node 3" src="https://github.com/user-attachments/assets/9f886bbd-60d8-48f7-80a5-2cee2b05d5a9" />

#### Pembahasan

### Data placement
Atur data_placement dengan penempatan utama di node 1:

```python
docker exec yb-node1 bin/yugabyted configure data_placement --base_dir=/home/yugabyte/var/node1 --fault_tolerance=zone
```

<img width="920" height="126" alt="05" src="https://github.com/user-attachments/assets/daaaafdc-490a-4935-a79d-3de47be9c683" />

#### Pembahasan

Membuka UI web : http://localhost:15433

<img width="957" height="452" alt="06_UI web" src="https://github.com/user-attachments/assets/b3f9c100-0fba-477f-9c10-aa296622ad99" />

#### Pembahasan


## 3. Sharding

```python
docker exec -it yb-node1 bin/ysqlsh -h yb-node1 -U yugabyte -d yugabyte
```

<img width="574" height="50" alt="07" src="https://github.com/user-attachments/assets/d8f328d4-4b54-4acf-b30e-006bad7c4265" />

#### Pembahasan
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

---

<img width="792" height="380" alt="09" src="https://github.com/user-attachments/assets/f21038e4-e5bd-464a-b3d6-d2ffb45ae61d" />

#### Pembahasan
---

<img width="534" height="364" alt="10" src="https://github.com/user-attachments/assets/6fb45c95-9f19-43c7-a1d7-9d5f39709f8a" />

#### Pembahasan
---

<img width="602" height="377" alt="11" src="https://github.com/user-attachments/assets/0ba2ccc5-38c2-4a8e-b894-7670dbe7b67f" />

#### Pembahasan
---

<img width="643" height="380" alt="12" src="https://github.com/user-attachments/assets/18b0d1fd-f9d9-48a9-90d6-a800ff59828e" />

#### Pembahasan
---

<img width="936" height="262" alt="13" src="https://github.com/user-attachments/assets/4f0c0629-0511-481e-9ec8-55e93d4c35bf" />

#### Pembahasan
---

<img width="531" height="353" alt="14" src="https://github.com/user-attachments/assets/4e936159-39f8-4428-98f7-4b00eaedb77d" />

#### Pembahasan
---

<img width="575" height="362" alt="15" src="https://github.com/user-attachments/assets/f1c86d47-3191-49b6-bcc7-3bf4a8fa4f76" />

#### Pembahasan
---

<img width="605" height="376" alt="16" src="https://github.com/user-attachments/assets/f7c9ec42-1b4b-4022-902b-3074854de311" />

#### Pembahasan



## 4. Shutdown YugabyteDB

Untuk men-shutdown YugabyteDB, gunakan kode ini:

```python
docker stop yb-node3 yb-node2 yb-node1
docker ps -a
```

<img width="956" height="227" alt="17_shutdown" src="https://github.com/user-attachments/assets/7b3d23bf-b08e-4bc5-a81a-b8099d664bfe" />

#### Pembahasan

---

# TUGAS

Link sertifikat:

https://github.com/mexidasalaku-art/My_Certificate/tree/main/Sertifikat

---
# KESIMPULAN

---
# REFERENSI






