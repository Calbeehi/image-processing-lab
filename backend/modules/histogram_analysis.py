import cv2
import numpy as np


def plot_histogram(image):
    """Vẽ histogram của ảnh"""
    # Tạo ảnh nền trắng cho histogram
    hist_height = 256
    hist_width = 512
    hist_image = np.ones((hist_height, hist_width, 3), dtype=np.uint8) * 255

    colors = [(255, 0, 0), (0, 255, 0), (0, 0, 255)]  # B, G, R

    for i, color in enumerate(colors):
        hist = cv2.calcHist([image], [i], None, [256], [0, 256])
        cv2.normalize(hist, hist, 0, hist_height, cv2.NORM_MINMAX)

        for x in range(1, 256):
            cv2.line(
                hist_image,
                (2 * (x - 1), hist_height - int(hist[x - 1])),
                (2 * x, hist_height - int(hist[x])),
                color,
                1,
            )

    return hist_image


def histogram_matching(source, reference):
    """Histogram matching - điều chỉnh histogram của source theo reference"""
    matched = np.zeros_like(source)

    for i in range(3):
        source_hist, _ = np.histogram(source[:, :, i].flatten(), 256, [0, 256])
        ref_hist, _ = np.histogram(reference[:, :, i].flatten(), 256, [0, 256])

        source_cdf = source_hist.cumsum()
        source_cdf = (source_cdf / source_cdf[-1] * 255).astype(np.uint8)

        ref_cdf = ref_hist.cumsum()
        ref_cdf = (ref_cdf / ref_cdf[-1] * 255).astype(np.uint8)

        # Tạo lookup table
        lut = np.zeros(256, dtype=np.uint8)
        for j in range(256):
            diff = np.abs(ref_cdf - source_cdf[j])
            lut[j] = np.argmin(diff)

        matched[:, :, i] = lut[source[:, :, i]]

    return matched


def auto_contrast(image):
    """Tự động điều chỉnh contrast"""
    lab = cv2.cvtColor(image, cv2.COLOR_BGR2LAB)
    l, a, b = cv2.split(lab)

    # Tính percentile
    low = np.percentile(l, 2)
    high = np.percentile(l, 98)

    # Stretch histogram
    l = np.clip((l - low) * 255.0 / (high - low), 0, 255).astype(np.uint8)

    lab = cv2.merge([l, a, b])
    return cv2.cvtColor(lab, cv2.COLOR_LAB2BGR)
