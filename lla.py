import random
import os

def load_flashcards():
    """Membaca file flashcard2.txt dan mengembalikan list kosakata"""
    if not os.path.exists("flashcard2.txt"):
        return []

    with open("flashcard2.txt", "r") as file:
        data = file.readlines()

    flashcards = []
    for line in data:
        if "-" in line:
            english, indo = line.strip().split(" - ")
            flashcards.append((english, indo))

    return flashcards


def start_quiz():
    """Bagian mulai kuis"""
    flashcards = load_flashcards()

    # Jika file kosong
    if not flashcards:
        print("\n⚠️ Belum ada kosakata di file. Tambahkan dulu.\n")
        return

    # Acak soal
    random.shuffle(flashcards)

    score = 0

    print("\n===== MULAI KUIS =====\n")

    # Loop semua kosakata
    for english, indo in flashcards:
        print(f"Arti dari kata: {english}")
        answer = input("Jawaban kamu: ").strip().lower()

        # Cek benar atau tidak
        if answer == indo.lower():
            print("✔ Benar!\n")
            score += 1
        else:
            print(f"❌ Salah! Jawaban yang benar: {indo}\n")

    # Tampilkan skor akhir
    print("===== KUIS SELESAI =====")
    print(f"Skor akhir kamu: {score} / {len(flashcards)}\n")


def main_menu():
    """Menu utama program"""
    while True:
        print("=== LANGUAGE LEARNING APP ===")
        print("1. Mulai Kuis")
        print("2. Keluar")

        pilihan = input("Pilih menu (1/2): ")

        if pilihan == "1":
            start_quiz()
        elif pilihan == "2":
            print("\nProgram selesai. Terima kasih!\n")
            break
        else:
            print("Pilihan tidak valid.\n")


# A. Mulai program
main_menu()
