def bubble_sort(array, n):
    for i in range(n):
        for j in range(n - i - 1):
            if array[j] > array[j + 1]:
                array [j], array[j + 1] = array [j + 1], array[j]
    print ("Hasil Pengurutan:", end=" ")
    for i in range(n):
        print (array[i], end=" ")
    print()
    
    
def main(): 
    n = int(input("Masukkan jumlah elemen yan akan diurutkan: "))
    A = []
    for i in range(n):
        elemen  = int(input(f"Masukkan bilangan ke-{i+1} : "))
        A.append(elemen)
        
    bubble_sort(A, n)
    
    
if __name__ == "__main__":
    main()
            
