print("Kalkulator Sederhana model-1") # untuk menampilkan teks "Kalkulator sederhana model-1"

while True : # kondisi program melakukan perulangan

    angka1 = int(input("Masukan angka1: ")) # untuk user menginput data angka 1
    angka2 = int(input("Masukan angka2: ")) # untuk user menginput data angka 2

    print("") # untuk memberi jarak (opsional)
    print("1. Tambah (+)") # untuk menampilkan teks "1. Tambah (+)" sebagai pilihan operasi
    print("2. Kurang (-)") # untuk menampilkan teks "2. Kurang (-)" sebagai pilihan operasi
    print("3. Kali (X)") # untuk menampilkan teks "3. Kali (X)" sebagai pilihan operasi
    print("4. Bagi (/)") # untuk menampilkan teks "4. Bagi (/)" sebagai pilihan operasi

    pilih = int(input("Pilih No Operasi Bilangan: ")) # untuk user menginput data operasi pilihan menggunakan angka
    hasil = 0 # agar variabel hasil dimuali dari 0

    if (pilih == 1) : # jika user memilih operasi pertama maka sistem akan menjumlah bilangan dari variable angka1 dan angka2
        hasil = angka1 + angka2
        print("Hasilnya: ", hasil) # menampilkan hasil operasi yang dipilih
    elif (pilih == 2) : # jika user memilih operasi kedua maka sistem akan mengurang bilangan dari variable angka1 dan angka2
        hasil = angka1 - angka2
        print("Hasilnya: ", hasil) # menampilkan hasil operasi yang dipilih
    elif (pilih == 3) : # jika user memilih operasi ketiga maka sistem akan mengali bilangan dari variable angka1 dan angka2
        hasil = angka1 * angka2
        print("Hasilnya: ", hasil) # menampilkan hasil operasi yang dipilih
    elif (pilih == 4) : # jika user memilih operasi keempat maka sistem akan membagi bilangan dari variable angka1 dan angka2
        hasil = angka1 // angka2 # tanda "//" agar hasil pembagian bulat
        print("Hasilnya: ", hasil) # menampilkan hasil operasi yang dipilih

    ulang = input("Lanjut?: ") # inputan user untuk memilih ingin melanjutkan atau berhenti
    if ulang == "no" : # jika user mengetikan "no" maka program akan berhenti
        break