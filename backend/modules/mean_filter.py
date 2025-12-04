import cv2


def mean_filter_opencv_color(image, kernel_size):
    return cv2.blur(image, (kernel_size, kernel_size))
