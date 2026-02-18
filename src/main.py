import bubble_sort as bs
import insertion_sort as ins

def main():
    # Sample array to sort
    arr = [1, 5, 3, 2, 4]

    # Call the bubble sort function
    bs.bubble_sort(arr.copy())

    # Call the insertion sort function
    ins.insertion_sort(arr.copy())

if __name__ == "__main__":
    main()  