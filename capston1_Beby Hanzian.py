import pandas as pd
import mysql.connector 
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import math as mt

# MENGHUBUNGKAN KE DATABASE
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Nino407676!",
    database="gudang_data")
cursor = db.cursor()


# MEMBUAT FITUR-FITUR
# Fitur 1: Read Table
def read_table():
    query = "SELECT * FROM gudangX"
    df = pd.read_sql(query, db)
    print('\n ---------GUDANG TOKO---------')
    print(df)

# Fitur 2: Show Statistics 
def show_statistics():
    query = "SELECT * FROM gudangX"
    df = pd.read_sql(query, db)
    print('\n ---------STATISTIK GUDANG TOKO---------')
    print('Rata-rata HARGA SATUAN:', mt.ceil(df['HARGA_SATUAN'].mean()))
    print('Harga barang termahal:', mt.ceil(df['HARGA_SATUAN'].max()))
    print('Harga barang termurah:', mt.ceil(df['HARGA_SATUAN'].min()))
    print('Total Jumlah Barang:', df['JUMLAH_BARANG'].sum())
    print('Total Harga Barang:', df['HARGA_SATUAN'].sum())



#Fitur 3: Visualisasi Data
def visualisasi_data():
    while True:
        print("\n----- PILIH VISUALISASI DATA -----")
        print("1. Pie Chart Kategori")
        print('2. Line Chart Tanggal Beli')
        print('3. Histogram Jumlah Barang')
        print('4. Boxplot Harga Satuan')
        print("5. Kembali ke Menu Utama")
        pilih = input("Masukkan pilihan (1/2/3/4/5): ")
        df = pd.read_sql("SELECT * FROM gudangX", db)
        if pilih == "1":
            kategori = df['CATEGORY'].value_counts()
            kategori.plot.pie(autopct='%1.2f%%', figsize=(12,6), title="Kategori Barang")
            plt.show()
            plt.close()
            visualisasi_data()
        elif pilih == "2":
            tanggal_beli = df.groupby('TANGGAL_BELI').size()
            tanggal_beli.plot.line(figsize=(16,9), title="Jumlah Pembelian per Tanggal")
            plt.xlabel("Tanggal")
            plt.ylabel("Jumlah Pembelian")
            plt.show()
            plt.close()
            visualisasi_data()
        elif pilih == "3":
            df['JUMLAH_BARANG'].plot.hist(bins=5, rwidth=0.9, title="Distribusi Jumlah Barang")
            plt.xlabel("Jumlah Barang")
            plt.ylabel("Frekuensi")
            plt.show()
            plt.close()
            visualisasi_data()
        elif pilih == "4":
            df['HARGA_SATUAN'].plot.box(title="Distribusi Harga Satuan")
            plt.xlabel("Harga Satuan")
            plt.show()
            plt.close()
            visualisasi_data()
        elif pilih == "5":
            break
        else:
            print("Pilihan tidak ada. Silakan pilih nomor yang tersedia.")

# Fitur 4: Add Data, Delete Data, Filter Data, Manage Data, dan Menu Utama
def add_data():
    print("\n------ TAMBAH DATA ------ ")
    nomor = int(input("Masukkan nomor: "))
    nama_barang = input("Masukkan nama barang: ")
    kategori = input("Masukkan kategori: ")
    tanggal_beli = input("Masukkan tanggal beli (YYYY-MM-DD): ")
    jumlah_barang = int(input("Masukkan jumlah barang: "))
    harga_satuan = int (input("Masukkan harga satuan: "))
    query = 'insert into gudangX (NOMOR, NAMA_BARANG, CATEGORY, TANGGAL_BELI, JUMLAH_BARANG, HARGA_SATUAN) values (%s, %s, %s, %s, %s, %s)'
    values = (nomor, nama_barang, kategori, tanggal_beli, jumlah_barang, harga_satuan)
    cursor.execute(query, values)
    db.commit()
    print("Data berhasil ditambahkan.")

def delete_data():
    print("\n------ HAPUS DATA ------ ")
    hapus_ID = int(input("Masukkan ID data yang ingin dihapus: "))
    query = "DELETE FROM gudangX WHERE ID = %s"
    cursor.execute (query, (hapus_ID,) )
    db.commit()
    print("Data berhasil dihapus.")

def filter_data():
    print("\n------ FILTER DATA ------ ")
    filter_kategori = input("Masukkan kategori yang ingin difilter: ")
    query = "SELECT * FROM gudangX WHERE CATEGORY = %s"
    cursor.execute(query, (filter_kategori,))
    results = cursor.fetchall()
    if results:
        df = pd.DataFrame(results, columns=['ID', 'NOMOR', 'NAMA_BARANG', 'CATEGORY', 'TANGGAL_BELI', 'JUMLAH_BARANG', 'HARGA_SATUAN'])
        print(df)
    else:
        print("Tidak ada barang di gudang")

def manage_data():
    while True:
        print("\n------ MANAGE DATA ------")
        print("1. Tambah Data")
        print("2. Hapus Data")
        print("3. Filter Data")
        print("4. Kembali ke Menu Utama")
        pilihan = input("Masukkan pilihan (1/2/3/4): ")
        if pilihan == "1":
            add_data()
        elif pilihan == "2":
            delete_data()
        elif pilihan == "3":
            filter_data()
        elif pilihan == "4":
            break
        else:
            print("Pilihan tidak ditemukan, coba pilihan yang lain")

# Menu Utama
def menu():
    while True:
        print("\n----- MENU UTAMA -----")
        print("1. Read Data")
        print("2. Show Statistics")
        print("3. Visualisasi Data")
        print("4. Manage Data (Tambah, Hapus, Filter)")
        print("5. Keluar")
        pilihan = input("Masukkan pilihan (1/2/3/4/5): ")
        if pilihan == "1":
            read_table()
        elif pilihan == "2":
            show_statistics()
        elif pilihan == "3":
            visualisasi_data()
        elif pilihan == "4":
            manage_data()
        elif pilihan == "5":
            break
        else:
            print("Pilihan tidak ditemukan, coba pilihan yang lain")

# MENJALANKAN SISTEM INFORMASI GUDANG
menu()