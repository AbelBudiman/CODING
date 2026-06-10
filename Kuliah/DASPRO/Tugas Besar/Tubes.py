kendaraan = [
    {"nama": "Avanza", "harga": 300000, "status": "Tersedia"},
    {"nama": "Brio", "harga": 250000, "status": "Tersedia"},
    {"nama": "Vario", "harga": 100000, "status": "Tersedia"}
]

jumlah_kendaraan = 3

while True:
    print("===== SISTEM RENTAL KENDARAAN =====")
    print("1. Lihat Kendaraan")
    print("2. Tambah Kendaraan")
    print("3. Sewa Kendaraan")
    print("4. Kembalikan Kendaraan")
    print("5. Hitung Biaya Sewa")
    print("6. Keluar")

    pilihan = input("Pilih menu: ")

    if pilihan == "1":
        print("=== DAFTAR KENDARAAN ===")

        nomor = 1
        for data in kendaraan:
            print(nomor, ".", data["nama"], "| Rp", data["harga"], "|", data["status"])
            nomor = nomor + 1

    elif pilihan == "2":
        nama = input("Masukkan nama kendaraan: ")
        harga = int(input("Masukkan harga sewa per hari: "))

        kendaraan.append({
            "nama": nama,
            "harga": harga,
            "status": "Tersedia"
        })

        jumlah_kendaraan = jumlah_kendaraan + 1

        print("Kendaraan berhasil ditambahkan.")

    elif pilihan == "3":
        print("=== DAFTAR KENDARAAN ===")

        nomor = 1
        for data in kendaraan:
            print(nomor, ".", data["nama"], "| Rp", data["harga"], "|", data["status"])
            nomor = nomor + 1

        pilih = int(input("Pilih nomor kendaraan: "))

        if pilih >= 1 and pilih <= jumlah_kendaraan:

            if kendaraan[pilih - 1]["status"] == "Tersedia":
                kendaraan[pilih - 1]["status"] = "Disewa"
                print("Kendaraan berhasil disewa.")
            else:
                print("Kendaraan sedang disewa.")

        else:
            print("Pilihan tidak valid.")

    elif pilihan == "4":
        print("=== DAFTAR KENDARAAN ===")

        nomor = 1
        for data in kendaraan:
            print(nomor, ".", data["nama"], "| Rp", data["harga"], "|", data["status"])
            nomor = nomor + 1

        pilih = int(input("Pilih nomor kendaraan: "))

        if pilih >= 1 and pilih <= jumlah_kendaraan:

            if kendaraan[pilih - 1]["status"] == "Disewa":
                kendaraan[pilih - 1]["status"] = "Tersedia"
                print("Kendaraan berhasil dikembalikan.")
            else:
                print("Kendaraan belum disewa.")

        else:
            print("Pilihan tidak valid.")

    elif pilihan == "5":
        print("=== DAFTAR KENDARAAN ===")

        nomor = 1
        for data in kendaraan:
            print(nomor, ".", data["nama"], "| Rp", data["harga"], "|", data["status"])
            nomor = nomor + 1

        pilih = int(input("Pilih nomor kendaraan: "))
        hari = int(input("Lama sewa (hari): "))

        if pilih >= 1 and pilih <= jumlah_kendaraan:

            total = kendaraan[pilih - 1]["harga"] * hari

            print("=== DETAIL PEMBAYARAN ===")
            print("Kendaraan :", kendaraan[pilih - 1]["nama"])
            print("Lama Sewa :", hari, "hari")
            print("Total Bayar : Rp", total)

        else:
            print("Pilihan tidak valid.")

    elif pilihan == "6":
        print("Terima kasih telah menggunakan program.")
        break

    else:
        print("Menu tidak tersedia.")