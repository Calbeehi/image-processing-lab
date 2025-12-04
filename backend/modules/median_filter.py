import cv2


def median_filter_opencv(image, kernel_size=3):

    return cv2.medianBlur(image, kernel_size)
