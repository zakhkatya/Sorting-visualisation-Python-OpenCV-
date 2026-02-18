import cv2
import visualize_array as va

win = "BubbleSorting Visualization"

# Bubble Sort implementation with visualization
def bubble_sort(arr):
    print ("Original array:", arr)
    n = len(arr)
    for i in range(n):
        for j in range(0, n-i-1):
            va.visualize_array(arr, n, win, highlight1=j, highlight2=j+1)
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
            va.visualize_array(arr, n, win, highlight1=j, highlight2=j+1)
    print ("Bubble sort completed.")
    print ("Sorted array:", arr)
    cv2.destroyAllWindows()