def insertion_sort (array): 
    length = len (array) 
    for i in range(1, length) : 
        index = i 
        while index > 0 and array[index - 1] > array[index] : 
            array[index], array[index - 1] = array[index - 1],array[index]
            index -= 1
    print("Hasil Pengurutan: ", end=" ")
    for item in array:
        print(item, end=" ")
    print()
            
def main() : 
    n = int(input("Masukkan jumlah elemen yang diurutkan: "))
    A = []
    for i in range(n):
        elemen = int(input(f"masukkan bilangan ke-{i+1} : "))
        A.append(elemen)
        
        
    insertion_sort(A)
    
if __name__ == "__main__":
    main()