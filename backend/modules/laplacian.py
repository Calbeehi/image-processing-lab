import numpy as np
import cv2


def laplacian_filter_opencv_color(image):

    # Tách các kênh màu
    channels = cv2.split(image)
    filtered_channels = []

    for channel in channels:
        filtered_channel = cv2.Laplacian(channel, cv2.CV_64F)
        filtered_channels.append(np.uint8(np.clip(filtered_channel, 0, 255)))

    # Gộp lại các kênh màu đã xử lý
    return cv2.merge(filtered_channels)
