from flask import Flask, request, jsonify, send_file
import os
import cv2
import numpy as np
from flask_cors import CORS
import uuid


def read_image_unicode(filepath):
    """Đọc ảnh hỗ trợ đường dẫn Unicode (tiếng Việt)"""
    stream = np.fromfile(filepath, dtype=np.uint8)
    image = cv2.imdecode(stream, cv2.IMREAD_COLOR)
    return image


def save_image_unicode(filepath, image):
    """Lưu ảnh hỗ trợ đường dẫn Unicode (tiếng Việt)"""
    ext = os.path.splitext(filepath)[1]
    _, buffer = cv2.imencode(ext, image)
    buffer.tofile(filepath)


# === IMPORTS THEO ĐỀ MỤC ===

# Digital Imaging Fundamentals
from modules.preprocess import gray as convert_gray
from modules.color_transform import rgb_to_ycbcr, ycbcr_to_rgb, rgb_to_hsv, hsv_to_rgb

# Image Enhancement (Point Processing)
from modules.logarithmic import log_transform
from modules.power_law import power_law_transform
from modules.histogram_analysis import auto_contrast

# Histogram Processing
from modules.histogram_equalization import histogram_opencv
from modules.histogram_analysis import plot_histogram

# Spatial Filtering
from modules.laplacian import laplacian_filter_opencv_color
from modules.mean_filter import mean_filter_opencv_color
from modules.median_filter import median_filter_opencv
from modules.gaussian import add_gaussian_noise
from modules.salt_pepper import add_salt_and_pepper_noise

# Frequency Domain Processing
from modules.high_pass import highpass_filter_color
from modules.low_pass import lowpass_filter_color

# PCA & Image Compression (Lossless)
from modules.pca import apply_pca
from modules.huffman import huffman_encode, huffman_decode

# Image Restoration & Morphological Processing
from modules.wiener_filterring import wiener_filter_color
from modules.dilation import dilation_opencv
from modules.erosion import erosion_opencv
from modules.morphology import opening_opencv, closing_opencv

# Image Segmentation & JPEG Standard
from modules.threshold import global_threshold, otsu_threshold, adaptive_threshold
from modules.clustering import kmeans_clustering
from modules.feature_segmentation import watershed_segmentation
from modules.jpeg import compress_to_jpeg

# Face Detection
from modules.face_detection import detect_faces_haar, detect_eyes


app = Flask(__name__)
UPLOAD_FOLDER = "static/uploads"
RESULT_FOLDER = "static/results"
CORS(app)

CORS(app, resources={r"/upload": {"origins": "http://localhost:8000/"}})
CORS(app, resources={r"/process": {"origins": "http://localhost:8000/"}})

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(RESULT_FOLDER, exist_ok=True)
encoded_storage = {}


@app.route("/")
def home():
    return "Image Processing API is running!"


@app.route("/upload", methods=["POST"])
def upload_image():
    if "image" not in request.files:
        return jsonify({"error": "No file part"}), 400

    file = request.files["image"]
    if file.filename == "":
        return jsonify({"error": "No selected file"}), 400

    original_filename = file.filename
    ext = os.path.splitext(original_filename)[1]
    safe_filename = f"{uuid.uuid4().hex}{ext}"

    filepath = os.path.join(UPLOAD_FOLDER, safe_filename)
    file.save(filepath)

    return jsonify(
        {
            "message": "File uploaded successfully",
            "filepath": filepath,
            "original_filename": original_filename,
        }
    )


@app.route("/process", methods=["POST"])
def process_image():
    data = request.get_json()
    filepath = data.get("filepath")
    operation = data.get("operation")
    params = data.get("params", {})

    if not filepath or not os.path.exists(filepath):
        return jsonify({"error": "File not found"}), 404

    input_image = read_image_unicode(filepath)

    if input_image is None:
        return jsonify({"error": "Invalid image file"}), 400

    result_image = None

    # =====================================================
    # 1. DIGITAL IMAGING FUNDAMENTALS
    # =====================================================
    if operation == "gray":
        result_image = convert_gray(input_image)

    elif operation == "negative":
        result_image = 255 - input_image

    elif operation == "rgb_to_ycbcr":
        result_image = rgb_to_ycbcr(input_image)

    elif operation == "ycbcr_to_rgb":
        result_image = ycbcr_to_rgb(input_image)

    elif operation == "rgb_to_hsv":
        result_image = rgb_to_hsv(input_image)

    elif operation == "hsv_to_rgb":
        result_image = hsv_to_rgb(input_image)

    elif operation == "bit_plane_slicing":
        bit = params.get("bit", 7)  # 0-7
        gray_img = cv2.cvtColor(input_image, cv2.COLOR_BGR2GRAY)
        result_image = ((gray_img >> bit) & 1) * 255
        result_image = cv2.cvtColor(result_image.astype(np.uint8), cv2.COLOR_GRAY2BGR)

    # =====================================================
    # 2. IMAGE ENHANCEMENT (POINT PROCESSING)
    # =====================================================
    elif operation == "logarithmic":
        c = params.get("c", 1)
        result_image = log_transform(input_image, c)

    elif operation == "powerlaw":
        gamma = params.get("gamma", 0.4)
        c = params.get("c", 1)
        result_image = power_law_transform(input_image, gamma, c)

    elif operation == "contrast_stretching":
        r1 = params.get("r1", 70)
        s1 = params.get("s1", 0)
        r2 = params.get("r2", 180)
        s2 = params.get("s2", 255)
        result_image = input_image.copy().astype(np.float32)
        result_image = np.where(
            result_image < r1,
            (s1 / r1) * result_image,
            np.where(
                result_image <= r2,
                ((s2 - s1) / (r2 - r1)) * (result_image - r1) + s1,
                ((255 - s2) / (255 - r2)) * (result_image - r2) + s2,
            ),
        )
        result_image = np.clip(result_image, 0, 255).astype(np.uint8)

    elif operation == "thresholding_binary":
        threshold = params.get("threshold", 127)
        gray_img = cv2.cvtColor(input_image, cv2.COLOR_BGR2GRAY)
        _, result_image = cv2.threshold(gray_img, threshold, 255, cv2.THRESH_BINARY)
        result_image = cv2.cvtColor(result_image, cv2.COLOR_GRAY2BGR)

    elif operation == "brightness":
        value = params.get("value", 30)
        hsv = cv2.cvtColor(input_image, cv2.COLOR_BGR2HSV)
        h, s, v = cv2.split(hsv)
        v = np.clip(v.astype(np.int16) + value, 0, 255).astype(np.uint8)
        hsv = cv2.merge([h, s, v])
        result_image = cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR)

    elif operation == "contrast":
        alpha = params.get("alpha", 1.5)
        result_image = np.clip(alpha * input_image + (1 - alpha) * 128, 0, 255).astype(
            np.uint8
        )

    elif operation == "auto_contrast":
        result_image = auto_contrast(input_image)

    # =====================================================
    # 3. HISTOGRAM PROCESSING
    # =====================================================
    elif operation == "histogram_equalization":
        result_image = histogram_opencv(input_image)

    elif operation == "clahe":
        clip_limit = params.get("clip_limit", 2.0)
        tile_size = params.get("tile_size", 8)
        lab = cv2.cvtColor(input_image, cv2.COLOR_BGR2LAB)
        clahe = cv2.createCLAHE(
            clipLimit=clip_limit, tileGridSize=(tile_size, tile_size)
        )
        lab[:, :, 0] = clahe.apply(lab[:, :, 0])
        result_image = cv2.cvtColor(lab, cv2.COLOR_LAB2BGR)

    elif operation == "plot_histogram":
        result_image = plot_histogram(input_image)

    elif operation == "histogram_matching":
        # Histogram specification/matching
        ref_hist = params.get("target_mean", 128)
        gray_img = cv2.cvtColor(input_image, cv2.COLOR_BGR2GRAY)
        equalized = cv2.equalizeHist(gray_img)
        result_image = cv2.cvtColor(equalized, cv2.COLOR_GRAY2BGR)

    # =====================================================
    # 4. SPATIAL FILTERING
    # =====================================================
    # --- Smoothing Filters ---
    elif operation == "mean_filter":
        kernel_size = params.get("kernel_size", 3)
        result_image = mean_filter_opencv_color(input_image, kernel_size=kernel_size)

    elif operation == "median_filter":
        kernel_size = params.get("kernel_size", 3)
        result_image = median_filter_opencv(input_image, kernel_size=kernel_size)

    elif operation == "gaussian_blur":
        kernel_size = params.get("kernel_size", 5)
        sigma = params.get("sigma", 1.0)
        if kernel_size % 2 == 0:
            kernel_size += 1
        result_image = cv2.GaussianBlur(input_image, (kernel_size, kernel_size), sigma)

    elif operation == "bilateral_filter":
        d = params.get("d", 9)
        sigma_color = params.get("sigma_color", 75)
        sigma_space = params.get("sigma_space", 75)
        result_image = cv2.bilateralFilter(input_image, d, sigma_color, sigma_space)

    # --- Sharpening Filters ---
    elif operation == "laplacian":
        result_image = laplacian_filter_opencv_color(input_image)

    elif operation == "sobel":
        ksize = params.get("ksize", 3)
        gray = cv2.cvtColor(input_image, cv2.COLOR_BGR2GRAY)
        sobel_x = cv2.Sobel(gray, cv2.CV_64F, 1, 0, ksize=ksize)
        sobel_y = cv2.Sobel(gray, cv2.CV_64F, 0, 1, ksize=ksize)
        sobel = np.sqrt(sobel_x**2 + sobel_y**2)
        sobel = np.uint8(np.clip(sobel, 0, 255))
        result_image = cv2.cvtColor(sobel, cv2.COLOR_GRAY2BGR)

    elif operation == "prewitt":
        gray = cv2.cvtColor(input_image, cv2.COLOR_BGR2GRAY)
        kernel_x = np.array([[-1, 0, 1], [-1, 0, 1], [-1, 0, 1]])
        kernel_y = np.array([[-1, -1, -1], [0, 0, 0], [1, 1, 1]])
        prewitt_x = cv2.filter2D(gray, cv2.CV_64F, kernel_x)
        prewitt_y = cv2.filter2D(gray, cv2.CV_64F, kernel_y)
        prewitt = np.sqrt(prewitt_x**2 + prewitt_y**2)
        prewitt = np.uint8(np.clip(prewitt, 0, 255))
        result_image = cv2.cvtColor(prewitt, cv2.COLOR_GRAY2BGR)

    elif operation == "canny":
        threshold1 = params.get("threshold1", 100)
        threshold2 = params.get("threshold2", 200)
        edges = cv2.Canny(input_image, threshold1, threshold2)
        result_image = cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)

    elif operation == "sharpen":
        kernel = np.array([[0, -1, 0], [-1, 5, -1], [0, -1, 0]])
        result_image = cv2.filter2D(input_image, -1, kernel)

    elif operation == "unsharp_mask":
        sigma = params.get("sigma", 1.0)
        strength = params.get("strength", 1.5)
        blurred = cv2.GaussianBlur(input_image, (0, 0), sigma)
        result_image = cv2.addWeighted(input_image, 1 + strength, blurred, -strength, 0)

    # --- Noise ---
    elif operation == "add_gaussian_noise":
        mean = params.get("mean", 0)
        sigma = params.get("sigma", 25)
        result_image = add_gaussian_noise(input_image, mean=mean, sigma=sigma)

    elif operation == "add_salt_pepper_noise":
        salt_prob = params.get("salt", 0.02)
        pepper_prob = params.get("pepper", 0.02)
        result_image = add_salt_and_pepper_noise(input_image, salt_prob, pepper_prob)

    # =====================================================
    # 5. FREQUENCY DOMAIN PROCESSING
    # =====================================================
    elif operation == "highpass":
        cutoff = params.get("cutoff", 30)
        result_image = highpass_filter_color(input_image, cutoff=cutoff)

    elif operation == "lowpass":
        cutoff = params.get("cutoff", 30)
        result_image = lowpass_filter_color(input_image, cutoff=cutoff)

    elif operation == "dft_magnitude":
        gray = cv2.cvtColor(input_image, cv2.COLOR_BGR2GRAY)
        dft = cv2.dft(np.float32(gray), flags=cv2.DFT_COMPLEX_OUTPUT)
        dft_shift = np.fft.fftshift(dft)
        magnitude = cv2.magnitude(dft_shift[:, :, 0], dft_shift[:, :, 1])
        magnitude = np.log(magnitude + 1)
        magnitude = cv2.normalize(magnitude, None, 0, 255, cv2.NORM_MINMAX)
        result_image = cv2.cvtColor(magnitude.astype(np.uint8), cv2.COLOR_GRAY2BGR)

    elif operation == "butterworth_lowpass":
        cutoff = params.get("cutoff", 30)
        order = params.get("order", 2)
        gray = cv2.cvtColor(input_image, cv2.COLOR_BGR2GRAY)
        rows, cols = gray.shape
        crow, ccol = rows // 2, cols // 2
        u = np.arange(rows)
        v = np.arange(cols)
        u, v = np.meshgrid(u - crow, v - ccol, indexing="ij")
        D = np.sqrt(u**2 + v**2)
        H = 1 / (1 + (D / cutoff) ** (2 * order))
        dft = cv2.dft(np.float32(gray), flags=cv2.DFT_COMPLEX_OUTPUT)
        dft_shift = np.fft.fftshift(dft)
        dft_shift[:, :, 0] *= H
        dft_shift[:, :, 1] *= H
        dft_ishift = np.fft.ifftshift(dft_shift)
        img_back = cv2.idft(dft_ishift)
        img_back = cv2.magnitude(img_back[:, :, 0], img_back[:, :, 1])
        result_image = cv2.normalize(img_back, None, 0, 255, cv2.NORM_MINMAX).astype(
            np.uint8
        )
        result_image = cv2.cvtColor(result_image, cv2.COLOR_GRAY2BGR)

    elif operation == "butterworth_highpass":
        cutoff = params.get("cutoff", 30)
        order = params.get("order", 2)
        gray = cv2.cvtColor(input_image, cv2.COLOR_BGR2GRAY)
        rows, cols = gray.shape
        crow, ccol = rows // 2, cols // 2
        u = np.arange(rows)
        v = np.arange(cols)
        u, v = np.meshgrid(u - crow, v - ccol, indexing="ij")
        D = np.sqrt(u**2 + v**2)
        D[crow, ccol] = 1  # Avoid division by zero
        H = 1 / (1 + (cutoff / D) ** (2 * order))
        dft = cv2.dft(np.float32(gray), flags=cv2.DFT_COMPLEX_OUTPUT)
        dft_shift = np.fft.fftshift(dft)
        dft_shift[:, :, 0] *= H
        dft_shift[:, :, 1] *= H
        dft_ishift = np.fft.ifftshift(dft_shift)
        img_back = cv2.idft(dft_ishift)
        img_back = cv2.magnitude(img_back[:, :, 0], img_back[:, :, 1])
        result_image = cv2.normalize(img_back, None, 0, 255, cv2.NORM_MINMAX).astype(
            np.uint8
        )
        result_image = cv2.cvtColor(result_image, cv2.COLOR_GRAY2BGR)

    elif operation == "gaussian_lowpass_freq":
        cutoff = params.get("cutoff", 30)
        gray = cv2.cvtColor(input_image, cv2.COLOR_BGR2GRAY)
        rows, cols = gray.shape
        crow, ccol = rows // 2, cols // 2
        u = np.arange(rows)
        v = np.arange(cols)
        u, v = np.meshgrid(u - crow, v - ccol, indexing="ij")
        D = np.sqrt(u**2 + v**2)
        H = np.exp(-(D**2) / (2 * (cutoff**2)))
        dft = cv2.dft(np.float32(gray), flags=cv2.DFT_COMPLEX_OUTPUT)
        dft_shift = np.fft.fftshift(dft)
        dft_shift[:, :, 0] *= H
        dft_shift[:, :, 1] *= H
        dft_ishift = np.fft.ifftshift(dft_shift)
        img_back = cv2.idft(dft_ishift)
        img_back = cv2.magnitude(img_back[:, :, 0], img_back[:, :, 1])
        result_image = cv2.normalize(img_back, None, 0, 255, cv2.NORM_MINMAX).astype(
            np.uint8
        )
        result_image = cv2.cvtColor(result_image, cv2.COLOR_GRAY2BGR)

    elif operation == "gaussian_highpass_freq":
        cutoff = params.get("cutoff", 30)
        gray = cv2.cvtColor(input_image, cv2.COLOR_BGR2GRAY)
        rows, cols = gray.shape
        crow, ccol = rows // 2, cols // 2
        u = np.arange(rows)
        v = np.arange(cols)
        u, v = np.meshgrid(u - crow, v - ccol, indexing="ij")
        D = np.sqrt(u**2 + v**2)
        H = 1 - np.exp(-(D**2) / (2 * (cutoff**2)))
        dft = cv2.dft(np.float32(gray), flags=cv2.DFT_COMPLEX_OUTPUT)
        dft_shift = np.fft.fftshift(dft)
        dft_shift[:, :, 0] *= H
        dft_shift[:, :, 1] *= H
        dft_ishift = np.fft.ifftshift(dft_shift)
        img_back = cv2.idft(dft_ishift)
        img_back = cv2.magnitude(img_back[:, :, 0], img_back[:, :, 1])
        result_image = cv2.normalize(img_back, None, 0, 255, cv2.NORM_MINMAX).astype(
            np.uint8
        )
        result_image = cv2.cvtColor(result_image, cv2.COLOR_GRAY2BGR)

    # =====================================================
    # 6. PCA & IMAGE COMPRESSION (LOSSLESS)
    # =====================================================
    elif operation == "pca":
        num_components = params.get("num_components", 50)
        result_image = apply_pca(input_image, num_components)

    elif operation == "huffman_encode":
        encoded_data, huffman_codes, shape = huffman_encode(input_image)
        encoded_storage[filepath] = (encoded_data, huffman_codes, shape)
        original_size = input_image.size
        compressed_size = len(encoded_data) // 8
        compression_ratio = original_size / max(compressed_size, 1)
        return jsonify(
            {
                "message": "Image compressed successfully using Huffman coding",
                "original_size_bytes": original_size,
                "compressed_size_bytes": compressed_size,
                "compression_ratio": round(compression_ratio, 2),
                "encoded_length_bits": len(encoded_data),
            }
        )

    elif operation == "huffman_decode":
        if filepath not in encoded_storage:
            return jsonify({"error": "No encoded data found for this image"}), 404
        encoded_data, huffman_codes, shape = encoded_storage[filepath]
        result_image = huffman_decode(encoded_data, huffman_codes, shape)

    elif operation == "rle_encode":
        gray = cv2.cvtColor(input_image, cv2.COLOR_BGR2GRAY)
        flat = gray.flatten()
        encoded = []
        prev = flat[0]
        count = 1
        for pixel in flat[1:]:
            if pixel == prev and count < 255:
                count += 1
            else:
                encoded.append((prev, count))
                prev = pixel
                count = 1
        encoded.append((prev, count))
        original_size = len(flat)
        compressed_size = len(encoded) * 2
        compression_ratio = original_size / compressed_size
        return jsonify(
            {
                "message": "Image compressed using RLE",
                "original_size": original_size,
                "compressed_size": compressed_size,
                "compression_ratio": round(compression_ratio, 2),
            }
        )

    # =====================================================
    # 7. IMAGE RESTORATION & MORPHOLOGICAL PROCESSING
    # =====================================================
    # --- Image Restoration ---
    elif operation == "wiener_filter":
        kernel_size = params.get("kernel_size", 30)
        noise_var = params.get("noise_var", 0.01)
        result_image = wiener_filter_color(input_image, kernel_size, noise_var)

    elif operation == "inpaint":
        mask = params.get("mask", None)
        if mask is None:
            gray = cv2.cvtColor(input_image, cv2.COLOR_BGR2GRAY)
            mask = cv2.threshold(gray, 250, 255, cv2.THRESH_BINARY)[1]
        else:
            mask = np.array(mask, dtype=np.uint8)
        result_image = cv2.inpaint(input_image, mask, 3, cv2.INPAINT_TELEA)

    elif operation == "deblur_wiener":
        kernel_size = params.get("kernel_size", 15)
        noise_var = params.get("noise_var", 0.001)
        result_image = wiener_filter_color(input_image, kernel_size, noise_var)

    # --- Morphological Processing ---
    elif operation == "dilation":
        kernel_size = params.get("kernel_size", 5)
        iterations = params.get("iterations", 1)
        result_image = dilation_opencv(input_image, kernel_size, iterations)

    elif operation == "erosion":
        kernel_size = params.get("kernel_size", 5)
        iterations = params.get("iterations", 1)
        result_image = erosion_opencv(input_image, kernel_size, iterations)

    elif operation == "opening":
        kernel_size = params.get("kernel_size", 5)
        iterations = params.get("iterations", 1)
        result_image = opening_opencv(input_image, kernel_size, iterations)

    elif operation == "closing":
        kernel_size = params.get("kernel_size", 5)
        iterations = params.get("iterations", 1)
        result_image = closing_opencv(input_image, kernel_size, iterations)

    elif operation == "morphological_gradient":
        kernel_size = params.get("kernel_size", 5)
        kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (kernel_size, kernel_size))
        result_image = cv2.morphologyEx(input_image, cv2.MORPH_GRADIENT, kernel)

    elif operation == "tophat":
        kernel_size = params.get("kernel_size", 9)
        kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (kernel_size, kernel_size))
        result_image = cv2.morphologyEx(input_image, cv2.MORPH_TOPHAT, kernel)

    elif operation == "blackhat":
        kernel_size = params.get("kernel_size", 9)
        kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (kernel_size, kernel_size))
        result_image = cv2.morphologyEx(input_image, cv2.MORPH_BLACKHAT, kernel)

    elif operation == "skeleton":
        gray = cv2.cvtColor(input_image, cv2.COLOR_BGR2GRAY)
        _, binary = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)
        skeleton = np.zeros(binary.shape, np.uint8)
        element = cv2.getStructuringElement(cv2.MORPH_CROSS, (3, 3))
        while True:
            opened = cv2.morphologyEx(binary, cv2.MORPH_OPEN, element)
            temp = cv2.subtract(binary, opened)
            eroded = cv2.erode(binary, element)
            skeleton = cv2.bitwise_or(skeleton, temp)
            binary = eroded.copy()
            if cv2.countNonZero(binary) == 0:
                break
        result_image = cv2.cvtColor(skeleton, cv2.COLOR_GRAY2BGR)

    # =====================================================
    # 8. IMAGE SEGMENTATION & JPEG STANDARD
    # =====================================================
    # --- Thresholding ---
    elif operation == "global_threshold":
        threshold = params.get("threshold", 127)
        result_image = global_threshold(input_image, threshold)

    elif operation == "otsu_threshold":
        result_image = otsu_threshold(input_image)

    elif operation == "adaptive_threshold":
        block_size = params.get("block_size", 11)
        C = params.get("C", 2)
        result_image = adaptive_threshold(input_image, block_size, C)

    # --- Region-based Segmentation ---
    elif operation == "kmeans_segmentation":
        k = params.get("k", 3)
        max_iter = params.get("max_iter", 100)
        epsilon = params.get("epsilon", 0.2)
        result_image = kmeans_clustering(input_image, k, max_iter, epsilon)

    elif operation == "watershed":
        result_image = watershed_segmentation(input_image)

    elif operation == "grabcut":
        rect = params.get("rect", None)
        if rect is None:
            h, w = input_image.shape[:2]
            rect = (int(w * 0.1), int(h * 0.1), int(w * 0.8), int(h * 0.8))
        mask = np.zeros(input_image.shape[:2], np.uint8)
        bgd_model = np.zeros((1, 65), np.float64)
        fgd_model = np.zeros((1, 65), np.float64)
        cv2.grabCut(
            input_image, mask, rect, bgd_model, fgd_model, 5, cv2.GC_INIT_WITH_RECT
        )
        mask2 = np.where((mask == 2) | (mask == 0), 0, 1).astype("uint8")
        result_image = input_image * mask2[:, :, np.newaxis]

    # --- Edge-based Segmentation ---
    elif operation == "contour_detection":
        gray = cv2.cvtColor(input_image, cv2.COLOR_BGR2GRAY)
        _, thresh = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)
        contours, _ = cv2.findContours(thresh, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
        result_image = input_image.copy()
        cv2.drawContours(result_image, contours, -1, (0, 255, 0), 2)

    # --- JPEG Standard ---
    elif operation == "jpeg_compress":
        quality = params.get("quality", 90)
        result_path = compress_to_jpeg(input_image, quality)
        return send_file(
            result_path,
            mimetype="image/jpeg",
            as_attachment=True,
            download_name="compressed.jpg",
        )

    elif operation == "jpeg_quality_compare":
        qualities = [10, 30, 50, 70, 90]
        results = []
        for q in qualities:
            encode_param = [int(cv2.IMWRITE_JPEG_QUALITY), q]
            _, encoded = cv2.imencode(".jpg", input_image, encode_param)
            size = len(encoded)
            results.append({"quality": q, "size_bytes": size})
        return jsonify(
            {
                "message": "JPEG quality comparison",
                "original_size": input_image.size,
                "results": results,
            }
        )

    # =====================================================
    # 9. FACE DETECTION
    # =====================================================
    elif operation == "detect_faces":
        result_image = detect_faces_haar(input_image)

    elif operation == "detect_eyes":
        result_image = detect_eyes(input_image)

    elif operation == "detect_face_and_eyes":
        result_image = detect_faces_haar(input_image)
        result_image = detect_eyes(result_image)

    else:
        return jsonify({"error": f"Invalid operation: {operation}"}), 400

    # Lưu và trả về kết quả
    result_filename = f"result_{uuid.uuid4().hex}.jpg"
    temp_result_path = os.path.join(RESULT_FOLDER, result_filename)
    save_image_unicode(temp_result_path, result_image)

    return send_file(temp_result_path, mimetype="image/jpeg")


@app.route("/download/<filename>", methods=["GET"])
def download_file(filename):
    path = os.path.join(RESULT_FOLDER, filename)
    if os.path.exists(path):
        return send_file(path)
    return jsonify({"error": "File not found"}), 404


@app.route("/operations", methods=["GET"])
def list_operations():
    """Trả về danh sách tất cả các operations theo đề mục"""
    operations = {
        "1_digital_imaging_fundamentals": {
            "description": "Các phép biến đổi cơ bản của ảnh số",
            "operations": [
                "gray",
                "negative",
                "rgb_to_ycbcr",
                "ycbcr_to_rgb",
                "rgb_to_hsv",
                "hsv_to_rgb",
                "bit_plane_slicing",
            ],
        },
        "2_image_enhancement_point_processing": {
            "description": "Tăng cường ảnh - Xử lý điểm ảnh",
            "operations": [
                "logarithmic",
                "powerlaw",
                "contrast_stretching",
                "thresholding_binary",
                "brightness",
                "contrast",
                "auto_contrast",
            ],
        },
        "3_histogram_processing": {
            "description": "Xử lý histogram",
            "operations": [
                "histogram_equalization",
                "clahe",
                "plot_histogram",
                "histogram_matching",
            ],
        },
        "4_spatial_filtering": {
            "description": "Lọc trong miền không gian",
            "operations": {
                "smoothing": [
                    "mean_filter",
                    "median_filter",
                    "gaussian_blur",
                    "bilateral_filter",
                ],
                "sharpening": [
                    "laplacian",
                    "sobel",
                    "prewitt",
                    "canny",
                    "sharpen",
                    "unsharp_mask",
                ],
                "noise": ["add_gaussian_noise", "add_salt_pepper_noise"],
            },
        },
        "5_frequency_domain_processing": {
            "description": "Xử lý trong miền tần số",
            "operations": [
                "dft_magnitude",
                "lowpass",
                "highpass",
                "butterworth_lowpass",
                "butterworth_highpass",
                "gaussian_lowpass_freq",
                "gaussian_highpass_freq",
            ],
        },
        "6_pca_and_lossless_compression": {
            "description": "PCA và nén ảnh không mất mát",
            "operations": ["pca", "huffman_encode", "huffman_decode", "rle_encode"],
        },
        "7_image_restoration_and_morphology": {
            "description": "Khôi phục ảnh và xử lý hình thái học",
            "operations": {
                "restoration": ["wiener_filter", "inpaint", "deblur_wiener"],
                "morphology": [
                    "dilation",
                    "erosion",
                    "opening",
                    "closing",
                    "morphological_gradient",
                    "tophat",
                    "blackhat",
                    "skeleton",
                ],
            },
        },
        "8_image_segmentation_and_jpeg": {
            "description": "Phân vùng ảnh và chuẩn JPEG",
            "operations": {
                "thresholding": [
                    "global_threshold",
                    "otsu_threshold",
                    "adaptive_threshold",
                ],
                "region_based": ["kmeans_segmentation", "watershed", "grabcut"],
                "edge_based": ["contour_detection"],
                "jpeg": ["jpeg_compress", "jpeg_quality_compare"],
            },
        },
        "9_face_detection": {
            "description": "Phát hiện khuôn mặt",
            "operations": ["detect_faces", "detect_eyes", "detect_face_and_eyes"],
        },
    }
    return jsonify(operations)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
