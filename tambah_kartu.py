# Program Tambah Kosakata Baru
# File penyimpanan: flashcard.txt

def tambah_kosakata():
    # Membuka file dalam mode append (menambahkan data)
    with open("flashcard.txt", "a") as file:

        while True:
            print("\n=== Tambah Kosakata Baru ===")

            # B. Input kata bahasa Inggris
            english = input("Masukkan kata Bahasa Inggris: ")

            # C. Input arti bahasa Indonesia
            indo = input("Masukkan arti Bahasa Indonesia: ")

            # D. Simpan ke file "flashcard.txt"
            file.write(f"{english} - {indo}\n")
            print("Kosakata berhasil ditambahkan!\n")

            # E. Tanya apakah ingin menambah lagi
            tambah_lagi = input("Tambah lagi? (y/n): ").lower()

            if tambah_lagi != "y":
                break

    # F. Selesai
    print("Program selesai. Semua kosakata tersimpan.")


# Jalankan program
tambah_kosakata()
