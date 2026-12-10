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


## 4. Shutdown YugabyteDB

Untuk men-shutdown YugabyteDB, gunakan kode ini:

```python
docker stop yb-node3 yb-node2 yb-node1
docker ps -a
```

---

# TUGAS
---
# KESIMPULAN

---
# REFERENSI






