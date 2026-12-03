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

---
#  DASAR TEORI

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

## 2. gRPC
### 2.1 gRPC Server
### 2.2 gRPC Client

---
# TUGAS

---
# KESIMPULAN

---
# REFERENSI






