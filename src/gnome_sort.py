import cv2
import visualize_array as va

win = "GnomeSorting Visualization"

# Gnome Sort implementation with visualization
def gnome_sort(arr):
    print ("Original array:", arr)
    n = len(arr)
    index = 0
    while index < n:
        va.visualize_array(arr, n, win, highlight1=index)
        if index == 0 or arr[index] >= arr[index - 1]:
            index += 1
        else:
            arr[index], arr[index - 1] = arr[index - 1], arr[index]
            index -= 1
    print ("Gnome sort completed.")
    print ("Sorted array:", arr)

    cv2.destroyAllWindows()