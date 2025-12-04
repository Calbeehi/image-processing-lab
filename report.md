## Mục Lục

1. Giới thiệu
2. Digital Imaging Fundamentals
3. Image Enhancement - Point Processing
4. Histogram Processing
5. Spatial Filtering
6. Frequency Domain Processing
7. PCA & Image Compression
8. Image Restoration & Morphological Processing
9. Image Segmentation & JPEG Standard
10. Face Detection

---

## 1. Giới thiệu

Dự án này xây dựng một **API xử lý ảnh** sử dụng Flask, tích hợp các thuật toán xử lý ảnh số từ cơ bản đến nâng cao. Hệ thống được tổ chức theo các chủ đề chính trong lĩnh vực Computer Vision.

### Công nghệ sử dụng

- **Backend**: Flask (Python)
- **Thư viện xử lý ảnh**: OpenCV, NumPy
- **API**: RESTful API

---

## 2. Digital Imaging Fundamentals

### 2.1. Chuyển đổi ảnh xám (Grayscale)

**Lý thuyết**: Ảnh xám là ảnh chỉ chứa thông tin về cường độ sáng, mỗi pixel có giá trị từ 0 (đen) đến 255 (trắng).

**Công thức chuyển đổi**:
$$Gray = 0.299 \times R + 0.587 \times G + 0.114 \times B$$

**Thuật toán**:

```python
def gray(img):
    gray_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    return gray_img
```

### 2.2. Ảnh âm bản (Negative)

**Lý thuyết**: Đảo ngược giá trị pixel để tạo ảnh âm bản.

**Công thức**:
$$s = (L-1) - r$$

Trong đó:

- $s$: giá trị pixel đầu ra
- $r$: giá trị pixel đầu vào
- $L$: số mức xám (thường là 256)

### 2.3. Chuyển đổi không gian màu

#### RGB → YCbCr

**Lý thuyết**: YCbCr tách thông tin độ sáng (Y) và màu sắc (Cb, Cr).

**Công thức**:
$$Y = 0.299R + 0.587G + 0.114B$$
$$Cb = 128 - 0.169R - 0.331G + 0.500B$$
$$Cr = 128 + 0.500R - 0.419G - 0.081B$$

#### RGB → HSV

**Lý thuyết**: HSV biểu diễn màu theo Hue (sắc độ), Saturation (độ bão hòa), Value (độ sáng).

### 2.4. Bit Plane Slicing

**Lý thuyết**: Mỗi pixel 8-bit có thể được phân tách thành 8 mặt phẳng bit, từ bit 0 (LSB) đến bit 7 (MSB).

**Công thức**:
$$bit\_plane_i = \lfloor \frac{pixel}{2^i} \rfloor \mod 2$$

---

## 3. Image Enhancement - Point Processing

### 3.1. Biến đổi Logarithmic

**Lý thuyết**: Mở rộng vùng tối và nén vùng sáng của ảnh.

**Công thức**:
$$s = c \cdot \log(1 + r)$$

Trong đó:

- $c$: hằng số điều chỉnh
- $r$: giá trị pixel đầu vào (đã chuẩn hóa)

**Thuật toán**:

```python
def log_transform(image, c):
    image = np.array(image, dtype=np.float32)
    log_image = c * np.log(1 + image)
    log_image = np.uint8(255 * log_image / np.max(log_image))
    return log_image
```

### 3.2. Biến đổi Power-Law (Gamma)

**Lý thuyết**: Điều chỉnh độ sáng tổng thể của ảnh.

**Công thức**:
$$s = c \cdot r^{\gamma}$$

Trong đó:

- $\gamma < 1$: làm sáng ảnh
- $\gamma > 1$: làm tối ảnh
- $\gamma = 1$: giữ nguyên

**Thuật toán**:

```python
def power_law_transform(image, gamma, c=1):
    image = np.array(image, dtype=np.float32) / 255.0
    power_image = c * np.power(image, gamma)
    power_image = np.uint8(255 * power_image)
    return power_image
```

### 3.3. Contrast Stretching

**Lý thuyết**: Kéo giãn histogram để tăng độ tương phản.

**Công thức** (Piecewise Linear):

$$
s = \begin{cases}
\frac{s_1}{r_1} \cdot r & \text{if } r < r_1 \\
\frac{s_2 - s_1}{r_2 - r_1}(r - r_1) + s_1 & \text{if } r_1 \leq r \leq r_2 \\
\frac{255 - s_2}{255 - r_2}(r - r_2) + s_2 & \text{if } r > r_2
\end{cases}
$$

---

## 4. Histogram Processing

### 4.1. Histogram Equalization

**Lý thuyết**: Phân bố lại các mức xám để histogram đồng đều hơn, tăng độ tương phản.

**Thuật toán**:

1. Tính histogram $h(r_k)$
2. Tính CDF (Cumulative Distribution Function):
   $$s_k = (L-1) \sum_{j=0}^{k} p_r(r_j)$$
3. Ánh xạ các giá trị pixel

**Thuật toán**:

```python
def histogram_opencv(input_image):
    gray_image = [[int(0.299*pixel[0] + 0.587*pixel[1] + 0.114*pixel[2])
                   for pixel in row] for row in input_image]
    gray_image_np = np.array(gray_image, dtype=np.uint8)
    opencv_equalized = cv2.equalizeHist(gray_image_np)
    return opencv_equalized
```

### 4.2. CLAHE (Contrast Limited Adaptive Histogram Equalization)

**Lý thuyết**: Cải tiến của Histogram Equalization, áp dụng cục bộ và giới hạn độ tương phản để tránh nhiễu.

**Tham số**:

- `clipLimit`: Giới hạn tương phản (thường 2.0-4.0)
- `tileGridSize`: Kích thước ô lưới (thường 8x8)

---

## 5. Spatial Filtering

### 5.1. Bộ lọc làm mịn (Smoothing Filters)

#### Mean Filter (Bộ lọc trung bình)

**Lý thuyết**: Thay thế mỗi pixel bằng giá trị trung bình của vùng lân cận.

**Kernel**:
$$H = \frac{1}{n^2} \begin{bmatrix} 1 & 1 & \cdots & 1 \\ 1 & 1 & \cdots & 1 \\ \vdots & \vdots & \ddots & \vdots \\ 1 & 1 & \cdots & 1 \end{bmatrix}$$

```python
def mean_filter_opencv_color(image, kernel_size):
    return cv2.blur(image, (kernel_size, kernel_size))
```

#### Median Filter (Bộ lọc trung vị)

**Lý thuyết**: Thay thế mỗi pixel bằng giá trị trung vị của vùng lân cận. Hiệu quả trong việc loại bỏ nhiễu muối tiêu.

```python
def median_filter_opencv(image, kernel_size=3):
    return cv2.medianBlur(image, kernel_size)
```

#### Gaussian Filter

**Lý thuyết**: Sử dụng kernel Gaussian, trọng số giảm dần từ tâm.

**Công thức kernel 2D Gaussian**:
$$G(x,y) = \frac{1}{2\pi\sigma^2} e^{-\frac{x^2 + y^2}{2\sigma^2}}$$

### 5.2. Bộ lọc làm sắc nét (Sharpening Filters)

#### Laplacian Filter

**Lý thuyết**: Phát hiện biên dựa trên đạo hàm bậc 2.

**Kernel Laplacian**:
$$\nabla^2 f = \frac{\partial^2 f}{\partial x^2} + \frac{\partial^2 f}{\partial y^2}$$

**Kernel rời rạc**:
$$H = \begin{bmatrix} 0 & 1 & 0 \\ 1 & -4 & 1 \\ 0 & 1 & 0 \end{bmatrix}$$

```python
def laplacian_filter_opencv_color(image):
    channels = cv2.split(image)
    filtered_channels = []
    for channel in channels:
        filtered_channel = cv2.Laplacian(channel, cv2.CV_64F)
        filtered_channels.append(np.uint8(np.clip(filtered_channel, 0, 255)))
    return cv2.merge(filtered_channels)
```

#### Sobel Operator

**Lý thuyết**: Phát hiện biên dựa trên đạo hàm bậc 1.

**Kernel**:
$$G_x = \begin{bmatrix} -1 & 0 & 1 \\ -2 & 0 & 2 \\ -1 & 0 & 1 \end{bmatrix}, \quad G_y = \begin{bmatrix} -1 & -2 & -1 \\ 0 & 0 & 0 \\ 1 & 2 & 1 \end{bmatrix}$$

**Độ lớn gradient**:
$$G = \sqrt{G_x^2 + G_y^2}$$

#### Prewitt Operator

**Kernel**:
$$G_x = \begin{bmatrix} -1 & 0 & 1 \\ -1 & 0 & 1 \\ -1 & 0 & 1 \end{bmatrix}, \quad G_y = \begin{bmatrix} -1 & -1 & -1 \\ 0 & 0 & 0 \\ 1 & 1 & 1 \end{bmatrix}$$

#### Canny Edge Detection

**Thuật toán**:

1. Làm mịn ảnh bằng Gaussian
2. Tính gradient (Sobel)
3. Non-maximum suppression
4. Double thresholding
5. Edge tracking by hysteresis

### 5.3. Thêm nhiễu (Noise)

#### Gaussian Noise

**Lý thuyết**: Nhiễu tuân theo phân phối Gaussian.

**Công thức phân phối**:
$$p(z) = \frac{1}{\sqrt{2\pi}\sigma} e^{-\frac{(z-\mu)^2}{2\sigma^2}}$$

```python
def add_gaussian_noise(image, mean, sigma):
    row, col, ch = image.shape
    gauss = np.random.normal(mean, sigma, (row, col, ch)).astype(np.uint8)
    noisy_image = cv2.add(image, gauss)
    return noisy_image
```

#### Salt & Pepper Noise

**Lý thuyết**: Nhiễu xung, pixel ngẫu nhiên trở thành đen (0) hoặc trắng (255).

---

## 6. Frequency Domain Processing

### 6.1. Biến đổi Fourier rời rạc (DFT)

**Lý thuyết**: Chuyển ảnh từ miền không gian sang miền tần số.

**Công thức DFT 2D**:
$$F(u,v) = \sum_{x=0}^{M-1} \sum_{y=0}^{N-1} f(x,y) e^{-j2\pi(\frac{ux}{M} + \frac{vy}{N})}$$

**Công thức IDFT**:
$$f(x,y) = \frac{1}{MN} \sum_{u=0}^{M-1} \sum_{v=0}^{N-1} F(u,v) e^{j2\pi(\frac{ux}{M} + \frac{vy}{N})}$$

### 6.2. Lowpass Filter (Bộ lọc thông thấp)

**Lý thuyết**: Loại bỏ tần số cao, giữ lại tần số thấp → làm mịn ảnh.

**Ideal Lowpass Filter**:
$$H(u,v) = \begin{cases} 1 & \text{if } D(u,v) \leq D_0 \\ 0 & \text{if } D(u,v) > D_0 \end{cases}$$

```python
def lowpass_filter(image, cutoff):
    dft = cv2.dft(np.float32(image), flags=cv2.DFT_COMPLEX_OUTPUT)
    dft_shift = np.fft.fftshift(dft)

    rows, cols = image.shape
    crow, ccol = rows // 2, cols // 2
    mask = np.zeros((rows, cols, 2), np.uint8)
    cv2.circle(mask, (ccol, crow), cutoff, (1, 1, 1), -1)

    filtered_dft = dft_shift * mask
    dft_ishift = np.fft.ifftshift(filtered_dft)
    img_back = cv2.idft(dft_ishift)
    img_back = cv2.magnitude(img_back[:,:,0], img_back[:,:,1])

    return np.uint8(img_back / np.max(img_back) * 255)
```

### 6.3. Highpass Filter (Bộ lọc thông cao)

**Lý thuyết**: Loại bỏ tần số thấp, giữ lại tần số cao → làm sắc nét, phát hiện biên.

**Ideal Highpass Filter**:
$$H(u,v) = \begin{cases} 0 & \text{if } D(u,v) \leq D_0 \\ 1 & \text{if } D(u,v) > D_0 \end{cases}$$

```python
def highpass_filter(image, cutoff):
    dft = cv2.dft(np.float32(image), flags=cv2.DFT_COMPLEX_OUTPUT)
    dft_shift = np.fft.fftshift(dft)

    rows, cols = image.shape
    crow, ccol = rows // 2, cols // 2
    mask = np.ones((rows, cols, 2), np.uint8)
    cv2.circle(mask, (ccol, crow), cutoff, (0, 0, 0), -1)

    filtered_dft = dft_shift * mask
    # ... (inverse DFT)
```

### 6.4. Butterworth Filter

**Lý thuyết**: Bộ lọc mượt hơn Ideal filter, không có hiện tượng ringing.

**Butterworth Lowpass**:
$$H(u,v) = \frac{1}{1 + \left[\frac{D(u,v)}{D_0}\right]^{2n}}$$

**Butterworth Highpass**:
$$H(u,v) = \frac{1}{1 + \left[\frac{D_0}{D(u,v)}\right]^{2n}}$$

Trong đó:

- $D(u,v)$: khoảng cách từ $(u,v)$ đến tâm
- $D_0$: tần số cắt
- $n$: bậc của bộ lọc

### 6.5. Gaussian Filter (Frequency Domain)

**Gaussian Lowpass**:
$$H(u,v) = e^{-\frac{D^2(u,v)}{2D_0^2}}$$

**Gaussian Highpass**:
$$H(u,v) = 1 - e^{-\frac{D^2(u,v)}{2D_0^2}}$$

---

## 7. PCA & Image Compression

### 7.1. PCA (Principal Component Analysis)

**Lý thuyết**: Giảm chiều dữ liệu bằng cách tìm các thành phần chính.

**Thuật toán**:

1. Chuẩn hóa dữ liệu (trừ mean)
2. Tính ma trận hiệp phương sai: $C = \frac{1}{n}X^TX$
3. Tìm eigenvectors và eigenvalues
4. Chọn $k$ thành phần chính có eigenvalue lớn nhất
5. Chiếu dữ liệu lên không gian mới

### 7.2. Huffman Coding

**Lý thuyết**: Mã hóa entropy không mất mát, sử dụng mã có độ dài thay đổi.

**Thuật toán**:

1. Tính tần suất xuất hiện của mỗi ký tự
2. Xây dựng cây Huffman:
   - Tạo node lá cho mỗi ký tự
   - Lặp: gộp 2 node có tần suất nhỏ nhất
3. Gán mã: đi từ gốc, trái = 0, phải = 1

**Tỷ lệ nén**:
$$Compression\ Ratio = \frac{Original\ Size}{Compressed\ Size}$$

### 7.3. RLE (Run-Length Encoding)

**Lý thuyết**: Mã hóa các chuỗi pixel liên tiếp có cùng giá trị.

**Ví dụ**:

- Input: `AAAABBBCC`
- Output: `(A,4)(B,3)(C,2)`

---

## 8. Image Restoration & Morphological Processing

### 8.1. Wiener Filter

**Lý thuyết**: Khôi phục ảnh bị mờ với sự hiện diện của nhiễu.

**Công thức trong miền tần số**:
$$\hat{F}(u,v) = \left[\frac{H^*(u,v)}{|H(u,v)|^2 + \frac{S_n(u,v)}{S_f(u,v)}}\right] G(u,v)$$

Trong đó:

- $H$: hàm truyền của hệ thống làm mờ
- $S_n$: phổ công suất nhiễu
- $S_f$: phổ công suất ảnh gốc

```python
def wiener_filter_channel(channel, kernel_size, noise_var=0.01):
    f = np.fft.fft2(channel)
    fshift = np.fft.fftshift(f)

    # Tạo kernel trong miền tần số
    H_conj = np.conj(kernel_fft)
    H_abs2 = np.abs(kernel_fft) ** 2
    Wiener_filter = H_conj / (H_abs2 + noise_var)

    result_shift = fshift * Wiener_filter
    # ... (inverse FFT)
```

### 8.2. Morphological Operations

#### Dilation (Giãn nở)

**Lý thuyết**: Mở rộng vùng sáng, thu hẹp vùng tối.

**Công thức**:
$$A \oplus B = \{z | (\hat{B})_z \cap A \neq \emptyset\}$$

```python
def dilation_opencv(image, kernel_size=5, iterations=1):
    kernel = np.ones((kernel_size, kernel_size), np.uint8)
    dilated_image = cv2.dilate(image, kernel, iterations=iterations)
    return dilated_image
```

#### Erosion (Co)

**Lý thuyết**: Thu hẹp vùng sáng, mở rộng vùng tối.

**Công thức**:
$$A \ominus B = \{z | (B)_z \subseteq A\}$$

```python
def erosion_opencv(image, kernel_size=5, iterations=1):
    kernel = np.ones((kernel_size, kernel_size), np.uint8)
    eroded_image = cv2.erode(image, kernel, iterations=iterations)
    return eroded_image
```

#### Opening (Mở)

**Lý thuyết**: Erosion sau đó Dilation. Loại bỏ nhiễu nhỏ, giữ hình dạng.

**Công thức**:
$$A \circ B = (A \ominus B) \oplus B$$

```python
def opening_opencv(image, kernel_size=5, iterations=1):
    kernel = np.ones((kernel_size, kernel_size), np.uint8)
    opened_image = cv2.morphologyEx(image, cv2.MORPH_OPEN, kernel, iterations=iterations)
    return opened_image
```

#### Closing (Đóng)

**Lý thuyết**: Dilation sau đó Erosion. Lấp đầy lỗ nhỏ, nối các vùng gần nhau.

**Công thức**:
$$A \bullet B = (A \oplus B) \ominus B$$

```python
def closing_opencv(image, kernel_size=5, iterations=1):
    kernel = np.ones((kernel_size, kernel_size), np.uint8)
    closed_image = cv2.morphologyEx(image, cv2.MORPH_CLOSE, kernel, iterations=iterations)
    return closed_image
```

#### Morphological Gradient

**Công thức**:
$$Gradient = Dilation - Erosion$$

#### Top-hat & Black-hat

**Top-hat**: Làm nổi bật vùng sáng nhỏ
$$Tophat = Image - Opening$$

**Black-hat**: Làm nổi bật vùng tối nhỏ
$$Blackhat = Closing - Image$$

---

## 9. Image Segmentation & JPEG Standard

### 9.1. Thresholding

#### Global Threshold

**Lý thuyết**: Phân ngưỡng với một giá trị cố định.

$$g(x,y) = \begin{cases} 255 & \text{if } f(x,y) > T \\ 0 & \text{otherwise} \end{cases}$$

#### Otsu's Method

**Lý thuyết**: Tự động tìm ngưỡng tối ưu bằng cách tối đa hóa phương sai giữa các lớp.

**Công thức**:
$$\sigma_B^2(t) = \omega_0(t)\omega_1(t)[\mu_0(t) - \mu_1(t)]^2$$

Trong đó:

- $\omega_0, \omega_1$: xác suất của 2 lớp
- $\mu_0, \mu_1$: mean của 2 lớp

#### Adaptive Threshold

**Lý thuyết**: Ngưỡng thay đổi theo vùng, phù hợp với ảnh có độ sáng không đều.

### 9.2. K-Means Clustering

**Lý thuyết**: Phân vùng ảnh dựa trên màu sắc.

**Thuật toán**:

1. Khởi tạo $k$ centroids ngẫu nhiên
2. Gán mỗi pixel vào cluster gần nhất
3. Cập nhật centroids = mean của cluster
4. Lặp lại bước 2-3 đến khi hội tụ

### 9.3. Watershed Segmentation

**Lý thuyết**: Xem ảnh gradient như bề mặt địa hình, "ngập nước" từ các cực tiểu.

**Thuật toán**:

1. Tính gradient magnitude
2. Tìm các marker (cực tiểu cục bộ)
3. "Ngập nước" từ các marker
4. Đường phân thủy = biên của các vùng

### 9.4. JPEG Compression

**Lý thuyết**: Nén ảnh mất mát sử dụng DCT.

**Các bước**:

1. Chuyển RGB → YCbCr
2. Downsampling (Cb, Cr)
3. Chia ảnh thành block 8x8
4. Áp dụng DCT 2D:
   $$F(u,v) = \frac{1}{4}C(u)C(v)\sum_{x=0}^{7}\sum_{y=0}^{7}f(x,y)\cos\frac{(2x+1)u\pi}{16}\cos\frac{(2y+1)v\pi}{16}$$
5. Quantization
6. Zigzag scanning
7. Entropy coding (Huffman)

---

## 10. Face Detection

### 10.1. Haar Cascade Classifier

**Lý thuyết**: Sử dụng các đặc trưng Haar-like features kết hợp với AdaBoost.

**Haar-like Features**:

- Edge features
- Line features
- Four-rectangle features

**Integral Image**: Tính tổng vùng chữ nhật trong O(1)
$$ii(x,y) = \sum_{x' \leq x, y' \leq y} i(x', y')$$

**Cascade Classifier**: Chuỗi các weak classifiers, reject nhanh các vùng không phải mặt.

**Thuật toán**:

```python
def detect_faces_haar(image):
    face_cascade = cv2.CascadeClassifier(
        cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
    )
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.1, 4)
    for (x, y, w, h) in faces:
        cv2.rectangle(image, (x, y), (x+w, y+h), (0, 255, 0), 2)
    return image
```

---

## Tổng kết

| Nhóm                         | Số thuật toán | Ứng dụng chính               |
| ---------------------------- | ------------- | ---------------------------- |
| Digital Imaging Fundamentals | 7             | Tiền xử lý cơ bản            |
| Image Enhancement            | 7             | Cải thiện chất lượng ảnh     |
| Histogram Processing         | 4             | Cân bằng độ tương phản       |
| Spatial Filtering            | 12            | Làm mịn, làm sắc nét         |
| Frequency Domain             | 7             | Lọc tần số                   |
| PCA & Compression            | 4             | Nén và giảm chiều            |
| Restoration & Morphology     | 11            | Khôi phục và xử lý hình thái |
| Segmentation & JPEG          | 8             | Phân vùng và nén ảnh         |
| Face Detection               | 3             | Nhận diện khuôn mặt          |

**Tổng cộng: 63+ operations**

---
