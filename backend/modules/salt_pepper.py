import cv2
import numpy as np


def add_salt_and_pepper_noise(image, salt_prob=0.02, pepper_prob=0.02):
    """
    Thêm nhiễu muối tiêu vào ảnh
    Args:
        image: ảnh đầu vào (numpy array)
        salt_prob: xác suất xuất hiện điểm trắng (muối)
        pepper_prob: xác suất xuất hiện điểm đen (tiêu)
    Returns:
        Ảnh đã thêm nhiễu
    """
    output = image.copy()

    # Tổng số pixel
    total_pixels = image.shape[0] * image.shape[1]

    # Thêm nhiễu muối (trắng)
    num_salt = int(total_pixels * salt_prob)
    salt_coords = [
        np.random.randint(0, image.shape[0], num_salt),
        np.random.randint(0, image.shape[1], num_salt),
    ]
    output[salt_coords[0], salt_coords[1]] = 255

    # Thêm nhiễu tiêu (đen)
    num_pepper = int(total_pixels * pepper_prob)
    pepper_coords = [
        np.random.randint(0, image.shape[0], num_pepper),
        np.random.randint(0, image.shape[1], num_pepper),
    ]
    output[pepper_coords[0], pepper_coords[1]] = 0

    return output
