def linear_search(A, n, k): # fungsi untuk melakukan pencarian linear
    #A adalah array yang akan dicari
    # n adalah julah elemen dalam array 
    # k adalah nilai yan dicari dalam array 

    for i in range (n):
        if A[i] == k:
            return i # mengembalikan indeks dari elemen yang ditemukan
    return -1 # mengembalikan -1 jika elemen tidak ditemukan dalam array    

def main(): #fungsi utama untuk menjalankan program
    #meminta pengguna memasukkan jumlah elemen 
    n = int(input("Masukkan ukuran array: "))
    #membuat array dengan elemen yang dimasukkan pengguna
    A = [int (input("Masukkkan elemen array : ")) for _ in range (n)]
    #meminta pengguna memasukkan nilai yang akan dicari
    kriteria = int(input("Masukkan kriteria yang akan dicari: "))
    #memanggil fungsi linear_search untuk mencari posisi elemen
    posisi = linear_search(A, n, kriteria)

    #mengecek apakah elemen ditemukan atau tidak
    if posisi != -1:
        print("Elemen yang dicari tidak ada")
    else:
        print(f"Elemen yang dicari ada pada indeks: {posisi}")

if __name__ == "__main__":
    main()