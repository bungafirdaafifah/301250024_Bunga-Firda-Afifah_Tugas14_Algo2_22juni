#Nama Program : Implementasi Refactor Mini Project Manajemen Mahasiswa
#Nim : 301250024
#Nama Pembuat : Bunga Firda Afifah
#Tanggal pembuatan : 22 Juni 2026
#Nama file : 301250024_BungaFirdaAfifah_Tugas_Algo2_22-06-2026

import json
import os


def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')


def tunggu_enter():
    input("\nTekan Enter untuk kembali ke menu...")


DATA_FILE = "data_mahasiswa.json"


def default_data():
    return {
        301250024: {
            "nama": "Bunga Firda Afifah",
            "kehadiran": 90,
            "tugas": 85,
            "quiz": 80,
            "uts": 88,
            "uas": 92
        },
        301250025: {
            "nama": "Andi Pratama",
            "kehadiran": 85,
            "tugas": 78,
            "quiz": 82,
            "uts": 80,
            "uas": 88
        },
        301250026: {
            "nama": "Siti Aisyah",
            "kehadiran": 95,
            "tugas": 90,
            "quiz": 85,
            "uts": 87,
            "uas": 91
        }
    }


def load_data():
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as file:
                data = json.load(file)
            return {int(k): v for k, v in data.items()}
        except (json.JSONDecodeError, OSError, ValueError):
            return default_data()
    return default_data()


def save_data():
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(data_mahasiswa, file, indent=2, ensure_ascii=False)
        file.write("\n")

def input_angka(pesan):
    while True:
        try:
            return int(input(pesan))
        except ValueError:
            print("Input tidak valid. Pastikan Anda memasukkan angka.")

data_mahasiswa = load_data()

def tambah_mahasiswa():
    try:
        nim = input_angka("Masukkan NIM: ")
    except ValueError:
        print("Input tidak valid. Pastikan Anda memasukkan angka untuk NIM.")
        return

    nama = input("Masukkan Nama: ")
    try:
        kehadiran = input_angka("Masukkan Kehadiran: ")
        tugas = input_angka("Masukkan Nilai Tugas: ")
        quiz = input_angka("Masukkan Nilai Quiz: ")
        uts = input_angka("Masukkan Nilai UTS: ")
        uas = input_angka("Masukkan Nilai UAS: ")
    except ValueError:
        print("Input tidak valid. Pastikan Anda memasukkan angka untuk nilai.")
        return

    data_mahasiswa[nim] = {
        "nama": nama,
        "kehadiran": kehadiran,
        "tugas": tugas,
        "quiz": quiz,
        "uts": uts,
        "uas": uas
    }
    save_data()
    print("Mahasiswa berhasil ditambahkan!")

def tampilkan_mahasiswa():
    print("\n===== DAFTAR MAHASISWA =====")
    if not data_mahasiswa:
        print("Belum ada data mahasiswa.")
        return

    for nim, mhs in data_mahasiswa.items():
        nilai_akhir = hitung_nilai_akhir(
            mhs["kehadiran"],
            mhs["quiz"],
            mhs["tugas"],
            mhs["uts"],
            mhs["uas"]
        )

        print(f"NIM: {nim}")
        print(f"Nama: {mhs['nama']}")
        print(f"Kehadiran: {mhs['kehadiran']}%")
        print(f"Nilai Tugas: {mhs['tugas']}")
        print(f"Nilai Quiz: {mhs['quiz']}")
        print(f"Nilai UTS: {mhs['uts']}")
        print(f"Nilai UAS: {mhs['uas']}")
        print(f"Nilai Akhir: {nilai_akhir:.2f}")
        print("-" * 30)

def update_mahasiswa():
    try:
        nim = input_angka("Masukkan NIM mahasiswa yang ingin diupdate: ")       
    except ValueError:
        print("Input tidak valid. Pastikan Anda memasukkan angka untuk NIM dan nilai.")
        return

    if nim in data_mahasiswa:
        print("\nData mahasiswa ditemukan")
        print("Nama: ", data_mahasiswa[nim]["nama"])
        nama = input("Masukkan Nama baru: ")

        try:
            kehadiran = input_angka("Masukkan Kehadiran: ")
            tugas = input_angka("Masukkan Nilai Tugas: ")
            quiz = input_angka("Masukkan Nilai Quiz: ")
            uts = input_angka("Masukkan Nilai UTS: ")
            uas = input_angka("Masukkan Nilai UAS: ")
        except ValueError:
            print("Input tidak valid. Pastikan Anda memasukkan angka untuk NIM dan nilai.")
            return

        data_mahasiswa[nim] = {
            "nama": nama,
            "kehadiran": kehadiran,
            "tugas": tugas,
            "quiz": quiz,
            "uts": uts,
            "uas": uas
        }
        save_data()
        print("Data mahasiswa berhasil diupdate!")
    else:
        print("Mahasiswa dengan NIM tersebut tidak ditemukan.")

def hapus_mahasiswa():
    try:
        nim = input_angka("Masukkan NIM mahasiswa yang ingin dihapus: ")
    except ValueError:
        print("Input tidak valid. Pastikan Anda memasukkan angka untuk NIM.")
        return

    if nim in data_mahasiswa:
        del data_mahasiswa[nim]
        save_data()
        print("Mahasiswa berhasil dihapus!")
    else:
        print("Mahasiswa dengan NIM tersebut tidak ditemukan.")


def search_mahasiswa():
    try:
        nim = input_angka("Masukkan NIM yang dicari: ")
    except ValueError:
        print("Input tidak valid. Pastikan Anda memasukkan angka untuk NIM.")
        return

    if nim in data_mahasiswa:
        mhs = data_mahasiswa[nim]
        nilai_akhir = hitung_nilai_akhir(
            mhs["kehadiran"],
            mhs["quiz"],
            mhs["tugas"],
            mhs["uts"],
            mhs["uas"]
        )

        print("\n===== DATA MAHASISWA =====")
        print("NIM        :", nim)
        print("Nama       :", mhs["nama"])
        print("Kehadiran  :", mhs["kehadiran"])
        print("Quiz       :", mhs["quiz"])
        print("Tugas      :", mhs["tugas"])
        print("UTS        :", mhs["uts"])
        print("UAS        :", mhs["uas"])
        print("Nilai Akhir:", round(nilai_akhir, 2))
    else:
        print("Data mahasiswa tidak ditemukan!")

def hitung_nilai_akhir(kehadiran, quiz, tugas, uts, uas):

    nilai_akhir = (
        (0.10 * kehadiran) +
        (0.15 * quiz) +
        (0.25 * tugas) +
        (0.25 * uts) +
        (0.25 * uas)
    )

    return nilai_akhir

def bubble_sort(data):
    print(""""Mengurutkan data mahasiswa berdasarkan nilai akhir tertinggi.""")
    print()
    print("===Data mahasiswa sebelum diurutkan:===")
    for nim, mhs in data.items():
        nilai_akhir = hitung_nilai_akhir(
            mhs["kehadiran"],
            mhs["quiz"],
            mhs["tugas"],
            mhs["uts"],
            mhs["uas"]
        )
        print(f"NIM: {nim}, Nama: {mhs['nama']}, Nilai Akhir: {nilai_akhir:.2f}")

    daftar = list(data.items())
    n = len(daftar)

    for i in range(n):
        for j in range(n - i - 1):
            nim_a, mhs_a = daftar[j]
            nim_b, mhs_b = daftar[j + 1]

            nilai_a = hitung_nilai_akhir(
                mhs_a["kehadiran"],
                mhs_a["quiz"],
                mhs_a["tugas"],
                mhs_a["uts"],
                mhs_a["uas"]
            )
            nilai_b = hitung_nilai_akhir(
                mhs_b["kehadiran"],
                mhs_b["quiz"],
                mhs_b["tugas"],
                mhs_b["uts"],
                mhs_b["uas"]
            )

            if nilai_a < nilai_b or (nilai_a == nilai_b and nim_a > nim_b):
                daftar[j], daftar[j + 1] = daftar[j + 1], daftar[j]

    print()
    print("===Data mahasiswa setelah diurutkan:=== ")
    for nim, mhs in daftar:
        nilai_akhir = hitung_nilai_akhir(
            mhs["kehadiran"],
            mhs["quiz"],
            mhs["tugas"],
            mhs["uts"],
            mhs["uas"]
        )
        print(f"NIM: {nim}, Nama: {mhs['nama']}, Nilai Akhir: {nilai_akhir:.2f}")

    return daftar

def main():
    while True:
        clear_screen()

        print("===Implementasi Refactor Mini Project Manajemen Mahasiswa===")
        print("NIM : 301250024")
        print("Nama : Bunga Firda Afifah")
        print("Tanggal Pembuatan : 22 Juni 2026")
        print()
        
        print("\n=== Manajemen Mahasiswa ===")
        print("1. Tambah Mahasiswa")
        print("2. Tampilkan Mahasiswa")
        print("3. Update Mahasiswa")
        print("4. Hapus Mahasiswa")
        print("5. Cari Mahasiswa")
        print("6. Urutkan Mahasiswa")
        print("7. Keluar")

        pilihan = input("Pilih menu: ")

        if pilihan == "1":
            tambah_mahasiswa()
            tunggu_enter()
        elif pilihan == "2":
            tampilkan_mahasiswa()
            tunggu_enter()
        elif pilihan == "3":
            update_mahasiswa()
            tunggu_enter()
        elif pilihan == "4":
            hapus_mahasiswa()
            tunggu_enter()
        elif pilihan == "5":
            search_mahasiswa()
            tunggu_enter()
        elif pilihan == "6":
            bubble_sort(data_mahasiswa)
            tunggu_enter()
        elif pilihan == "7":
            print("Terima kasih! Program selesai.")
            break
        else:
            print("Pilihan tidak valid. Silakan coba lagi.")
            tunggu_enter()


if __name__ == "__main__":
    main()