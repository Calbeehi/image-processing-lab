import numpy as np  # Thêm thư viện numpy
import cv2  # Thêm thư viện OpenCV


def histogram_opencv(input_image):
    gray_image = [
        [int(0.299 * pixel[0] + 0.587 * pixel[1] + 0.114 * pixel[2]) for pixel in row]
        for row in input_image
    ]
    gray_image_np = np.array(gray_image, dtype=np.uint8)
    opencv_equalized = cv2.equalizeHist(gray_image_np)
    return opencv_equalized
