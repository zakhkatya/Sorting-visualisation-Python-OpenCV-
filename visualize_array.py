import cv2
import numpy as np

BAR_WIDTH = 50
HEIGHT = 400

def visualize_array(arr, n):
    width = BAR_WIDTH * n # Calculate the width of the image based on the number of bars
    img = np.full((HEIGHT, width, 3), 255, dtype=np.uint8) # Create a white image (background)
    max_val = max(arr) # Find the maximum value in the array to scale the bars accordingly

    # Draw the bars for each element in the array
    for i in range(n):
        bar_height = int((arr[i] / max_val) * (HEIGHT - 20))
        p1 = (i * BAR_WIDTH, HEIGHT - bar_height)
        p2 = ((i + 1) * BAR_WIDTH - 10, HEIGHT)
        cv2.rectangle(img, p1, p2, (0, 0, 255), -1)

    # Display the image
    cv2.imshow('Sorting Visualization', img)
    cv2.waitKey(1)
        


