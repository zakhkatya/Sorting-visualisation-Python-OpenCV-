import cv2
import visualize_array as va

win = "InsertionSorting Visualization"

# Insertion Sort implementation with visualization
def insertion_sort(arr):
    print ("Original array:", arr)
    n = len(arr)
    for i in range(1, n):
        key = arr[i]
        j = i - 1
        va.visualize_array(arr, n, win, highlight1=i)
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
            va.visualize_array(arr, n, win, highlight1=j + 1)
        arr[j + 1] = key
        va.visualize_array(arr, n, win, highlight1=j + 1)
    print ("Insertion sort completed.")
    print ("Sorted array:", arr)
    cv2.destroyAllWindows()