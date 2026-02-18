import visualize_array as va
import cv2

win = "BubbleSorting Visualization"
# Bubble Sort implementation with visualization
def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
            va.visualize_array(arr, n, win)
            