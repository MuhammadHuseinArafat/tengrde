import sys 
def indeks_nilai_min(array: list[int], indeks_awal:int,int, n:int) -> int:
    nilai_min = array[indeks_awal]
    indeks_min = indeks_awal
    
    for i in range(indeks_min + 1, n):
        if array[i] < nilai_min:
            nilai_min = array[i]
            indeks_min = i
    return indeks_min

def selection_sort(array: list[int], n: int) -> None:
    for i in range(n):
        # Mencari indeks dari nilai minimum dalam sisa array
        indeks= indeks_nilai_min(array, i, n)
        array[i], array[indeks] = array[indeks], array[i]
        
def main () -> None:
    n = int(input("Masukkan jumlah elemen yan akan diurutkan: "))
    A = []
    
    for i in range(n):
        elemen = int(input(f"Masukkan elemen ke-{i+1}: "))
        A.append(elemen)
        
        selection_sort(A, n)
        
        
        print("Hasil Pengurutan Pilian: ", end="")
        for elemen in A: 
            print(elemen, end=" ")
        print() 
        
if __name__ == "__main__":
        main ()
        
        
        
        
        
        
        
        
        
        