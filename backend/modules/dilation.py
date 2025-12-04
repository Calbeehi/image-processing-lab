import cv2
import numpy as np


def dilation_opencv(image, kernel_size=5, iterations=1):
    # Tạo kernel (nhân) cho phép Dilation
    kernel = np.ones((kernel_size, kernel_size), np.uint8)

    # Áp dụng phép Dilation
    dilated_image = cv2.dilate(image, kernel, iterations=iterations)

    return dilated_image
