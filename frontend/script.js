const BACKEND_URL = "http://127.0.0.1:5000";

// ==================== OPERATION DEFINITIONS (THEO ĐỀ MỤC) ====================
const operations = {
    // 1. Digital Imaging Fundamentals
    digital_fundamentals: [
        { value: "gray", label: "Convert to Grayscale" },
        { value: "negative", label: "Negative Image" },
        { value: "rgb_to_ycbcr", label: "RGB → YCbCr" },
        { value: "ycbcr_to_rgb", label: "YCbCr → RGB" },
        { value: "rgb_to_hsv", label: "RGB → HSV" },
        { value: "hsv_to_rgb", label: "HSV → RGB" },
        { value: "bit_plane_slicing", label: "Bit Plane Slicing" }
    ],

    // 2. Image Enhancement (Point Processing)
    enhancement: [
        { value: "logarithmic", label: "Logarithmic Transform" },
        { value: "powerlaw", label: "Power-Law (Gamma) Transform" },
        { value: "contrast_stretching", label: "Contrast Stretching" },
        { value: "thresholding_binary", label: "Binary Thresholding" },
        { value: "brightness", label: "Adjust Brightness" },
        { value: "contrast", label: "Adjust Contrast" },
        { value: "auto_contrast", label: "Auto Contrast" }
    ],

    // 3. Histogram Processing
    histogram: [
        { value: "histogram_equalization", label: "Histogram Equalization" },
        { value: "clahe", label: "CLAHE (Adaptive)" },
        { value: "plot_histogram", label: "Plot Histogram" },
        { value: "histogram_matching", label: "Histogram Matching" }
    ],

    // 4. Spatial Filtering
    spatial_filtering: [
        // Smoothing
        { value: "mean_filter", label: "Mean Filter (Smoothing)" },
        { value: "median_filter", label: "Median Filter (Smoothing)" },
        { value: "gaussian_blur", label: "Gaussian Blur (Smoothing)" },
        { value: "bilateral_filter", label: "Bilateral Filter (Smoothing)" },
        // Sharpening
        { value: "laplacian", label: "Laplacian (Sharpening)" },
        { value: "sobel", label: "Sobel Edge Detection" },
        { value: "prewitt", label: "Prewitt Edge Detection" },
        { value: "canny", label: "Canny Edge Detection" },
        { value: "sharpen", label: "Sharpen Filter" },
        { value: "unsharp_mask", label: "Unsharp Mask" },
        // Noise
        { value: "add_gaussian_noise", label: "Add Gaussian Noise" },
        { value: "add_salt_pepper_noise", label: "Add Salt & Pepper Noise" }
    ],

    // 5. Frequency Domain Processing
    frequency_domain: [
        { value: "dft_magnitude", label: "DFT Magnitude Spectrum" },
        { value: "lowpass", label: "Ideal Low-Pass Filter" },
        { value: "highpass", label: "Ideal High-Pass Filter" },
        { value: "butterworth_lowpass", label: "Butterworth Low-Pass" },
        { value: "butterworth_highpass", label: "Butterworth High-Pass" },
        { value: "gaussian_lowpass_freq", label: "Gaussian Low-Pass" },
        { value: "gaussian_highpass_freq", label: "Gaussian High-Pass" }
    ],

    // 6. PCA & Image Compression (Lossless)
    compression_lossless: [
        { value: "pca", label: "PCA Compression" },
        { value: "huffman_encode", label: "Huffman Encoding" },
        { value: "huffman_decode", label: "Huffman Decoding" },
        { value: "rle_encode", label: "Run-Length Encoding (RLE)" }
    ],

    // 7. Image Restoration & Morphological Processing
    restoration_morphology: [
        // Restoration
        { value: "wiener_filter", label: "Wiener Filter (Restoration)" },
        { value: "inpaint", label: "Inpainting (Restoration)" },
        { value: "deblur_wiener", label: "Deblur - Wiener" },
        // Morphology
        { value: "dilation", label: "Dilation" },
        { value: "erosion", label: "Erosion" },
        { value: "opening", label: "Opening" },
        { value: "closing", label: "Closing" },
        { value: "morphological_gradient", label: "Morphological Gradient" },
        { value: "tophat", label: "Top-Hat Transform" },
        { value: "blackhat", label: "Black-Hat Transform" },
        { value: "skeleton", label: "Skeletonization" }
    ],

    // 8. Image Segmentation & JPEG Standard
    segmentation_jpeg: [
        // Thresholding
        { value: "global_threshold", label: "Global Threshold" },
        { value: "otsu_threshold", label: "Otsu Threshold" },
        { value: "adaptive_threshold", label: "Adaptive Threshold" },
        // Region-based
        { value: "kmeans_segmentation", label: "K-Means Segmentation" },
        { value: "watershed", label: "Watershed Segmentation" },
        { value: "grabcut", label: "GrabCut Segmentation" },
        // Edge-based
        { value: "contour_detection", label: "Contour Detection" },
        // JPEG
        { value: "jpeg_compress", label: "JPEG Compression" },
        { value: "jpeg_quality_compare", label: "JPEG Quality Comparison" }
    ],

    // 9. Face Detection
    face_detection: [
        { value: "detect_faces", label: "Detect Faces (Haar Cascade)" },
        { value: "detect_eyes", label: "Detect Eyes" },
        { value: "detect_face_and_eyes", label: "Detect Face & Eyes" }
    ]
};

// ==================== PARAMETER CONFIGURATIONS ====================
const paramConfigs = {
    // Digital Fundamentals
    bit_plane_slicing: `
        <label class="form-label"><i class="fas fa-layer-group me-1"></i>Bit Plane (0-7)</label>
        <input type="number" class="form-control" name="bit" value="7" min="0" max="7">
        <small class="text-muted">0 = LSB, 7 = MSB</small>
    `,

    // Enhancement
    logarithmic: `
        <label class="form-label"><i class="fas fa-superscript me-1"></i>Constant (c)</label>
        <input type="number" class="form-control" name="c" value="1" min="1" max="100">
    `,
    powerlaw: `
        <label class="form-label"><i class="fas fa-superscript me-1"></i>Gamma</label>
        <input type="number" class="form-control mb-2" name="gamma" value="0.4" min="0.1" max="5" step="0.1">
        <label class="form-label"><i class="fas fa-superscript me-1"></i>Constant (c)</label>
        <input type="number" class="form-control" name="c" value="1" min="1" max="100">
    `,
    contrast_stretching: `
        <label class="form-label"><i class="fas fa-arrow-left me-1"></i>r1 (Input low)</label>
        <input type="number" class="form-control mb-2" name="r1" value="70" min="0" max="255">
        <label class="form-label"><i class="fas fa-arrow-right me-1"></i>s1 (Output low)</label>
        <input type="number" class="form-control mb-2" name="s1" value="0" min="0" max="255">
        <label class="form-label"><i class="fas fa-arrow-left me-1"></i>r2 (Input high)</label>
        <input type="number" class="form-control mb-2" name="r2" value="180" min="0" max="255">
        <label class="form-label"><i class="fas fa-arrow-right me-1"></i>s2 (Output high)</label>
        <input type="number" class="form-control" name="s2" value="255" min="0" max="255">
    `,
    thresholding_binary: `
        <label class="form-label"><i class="fas fa-sliders-h me-1"></i>Threshold Value</label>
        <input type="number" class="form-control" name="threshold" value="127" min="0" max="255">
    `,
    brightness: `
        <label class="form-label"><i class="fas fa-sun me-1"></i>Brightness Value (-100 to 100)</label>
        <input type="number" class="form-control" name="value" value="30" min="-100" max="100">
    `,
    contrast: `
        <label class="form-label"><i class="fas fa-adjust me-1"></i>Contrast (Alpha)</label>
        <input type="number" class="form-control" name="alpha" value="1.5" min="0.5" max="3" step="0.1">
    `,

    // Histogram
    clahe: `
        <label class="form-label"><i class="fas fa-adjust me-1"></i>Clip Limit</label>
        <input type="number" class="form-control mb-2" name="clip_limit" value="2.0" min="1" max="10" step="0.5">
        <label class="form-label"><i class="fas fa-th me-1"></i>Tile Size</label>
        <input type="number" class="form-control" name="tile_size" value="8" min="2" max="16">
    `,

    // Spatial Filtering - Smoothing
    mean_filter: `
        <label class="form-label"><i class="fas fa-th me-1"></i>Kernel Size (odd number)</label>
        <input type="number" class="form-control" name="kernel_size" value="3" min="3" max="15" step="2">
    `,
    median_filter: `
        <label class="form-label"><i class="fas fa-th me-1"></i>Kernel Size (odd number)</label>
        <input type="number" class="form-control" name="kernel_size" value="3" min="3" max="15" step="2">
    `,
    gaussian_blur: `
        <label class="form-label"><i class="fas fa-th me-1"></i>Kernel Size (odd number)</label>
        <input type="number" class="form-control mb-2" name="kernel_size" value="5" min="3" max="31" step="2">
        <label class="form-label"><i class="fas fa-wave-square me-1"></i>Sigma</label>
        <input type="number" class="form-control" name="sigma" value="1.0" min="0.1" max="10" step="0.1">
    `,
    bilateral_filter: `
        <label class="form-label"><i class="fas fa-circle me-1"></i>Diameter</label>
        <input type="number" class="form-control mb-2" name="d" value="9" min="1" max="15">
        <label class="form-label"><i class="fas fa-palette me-1"></i>Sigma Color</label>
        <input type="number" class="form-control mb-2" name="sigma_color" value="75" min="1" max="200">
        <label class="form-label"><i class="fas fa-expand me-1"></i>Sigma Space</label>
        <input type="number" class="form-control" name="sigma_space" value="75" min="1" max="200">
    `,

    // Spatial Filtering - Sharpening
    sobel: `
        <label class="form-label"><i class="fas fa-th me-1"></i>Kernel Size (1, 3, 5, or 7)</label>
        <input type="number" class="form-control" name="ksize" value="3" min="1" max="7" step="2">
    `,
    canny: `
        <label class="form-label"><i class="fas fa-arrow-down me-1"></i>Threshold 1 (Low)</label>
        <input type="number" class="form-control mb-2" name="threshold1" value="100" min="0" max="500">
        <label class="form-label"><i class="fas fa-arrow-up me-1"></i>Threshold 2 (High)</label>
        <input type="number" class="form-control" name="threshold2" value="200" min="0" max="500">
    `,
    unsharp_mask: `
        <label class="form-label"><i class="fas fa-wave-square me-1"></i>Sigma</label>
        <input type="number" class="form-control mb-2" name="sigma" value="1.0" min="0.1" max="10" step="0.1">
        <label class="form-label"><i class="fas fa-bolt me-1"></i>Strength</label>
        <input type="number" class="form-control" name="strength" value="1.5" min="0.1" max="5" step="0.1">
    `,

    // Noise
    add_gaussian_noise: `
        <label class="form-label"><i class="fas fa-chart-line me-1"></i>Mean</label>
        <input type="number" class="form-control mb-2" name="mean" value="0" min="-50" max="50">
        <label class="form-label"><i class="fas fa-wave-square me-1"></i>Sigma (Standard Deviation)</label>
        <input type="number" class="form-control" name="sigma" value="25" min="1" max="100">
    `,
    add_salt_pepper_noise: `
        <label class="form-label"><i class="fas fa-circle me-1" style="color: #fff; text-shadow: 0 0 2px #000;"></i>Salt Probability</label>
        <input type="number" class="form-control mb-2" name="salt" value="0.02" min="0" max="0.5" step="0.01">
        <label class="form-label"><i class="fas fa-circle me-1"></i>Pepper Probability</label>
        <input type="number" class="form-control" name="pepper" value="0.02" min="0" max="0.5" step="0.01">
    `,

    // Frequency Domain
    lowpass: `
        <label class="form-label"><i class="fas fa-wave-square me-1"></i>Cutoff Frequency</label>
        <input type="number" class="form-control" name="cutoff" value="30" min="1" max="200">
    `,
    highpass: `
        <label class="form-label"><i class="fas fa-wave-square me-1"></i>Cutoff Frequency</label>
        <input type="number" class="form-control" name="cutoff" value="30" min="1" max="200">
    `,
    butterworth_lowpass: `
        <label class="form-label"><i class="fas fa-wave-square me-1"></i>Cutoff Frequency</label>
        <input type="number" class="form-control mb-2" name="cutoff" value="30" min="1" max="200">
        <label class="form-label"><i class="fas fa-sort-numeric-up me-1"></i>Order</label>
        <input type="number" class="form-control" name="order" value="2" min="1" max="10">
    `,
    butterworth_highpass: `
        <label class="form-label"><i class="fas fa-wave-square me-1"></i>Cutoff Frequency</label>
        <input type="number" class="form-control mb-2" name="cutoff" value="30" min="1" max="200">
        <label class="form-label"><i class="fas fa-sort-numeric-up me-1"></i>Order</label>
        <input type="number" class="form-control" name="order" value="2" min="1" max="10">
    `,
    gaussian_lowpass_freq: `
        <label class="form-label"><i class="fas fa-wave-square me-1"></i>Cutoff Frequency</label>
        <input type="number" class="form-control" name="cutoff" value="30" min="1" max="200">
    `,
    gaussian_highpass_freq: `
        <label class="form-label"><i class="fas fa-wave-square me-1"></i>Cutoff Frequency</label>
        <input type="number" class="form-control" name="cutoff" value="30" min="1" max="200">
    `,

    // PCA & Compression
    pca: `
        <label class="form-label"><i class="fas fa-layer-group me-1"></i>Number of Components</label>
        <input type="number" class="form-control" name="num_components" value="50" min="1" max="200">
        <small class="text-muted">Lower = more compression, less quality</small>
    `,

    // Restoration
    wiener_filter: `
        <label class="form-label"><i class="fas fa-th me-1"></i>Kernel Size</label>
        <input type="number" class="form-control mb-2" name="kernel_size" value="30" min="5" max="50">
        <label class="form-label"><i class="fas fa-chart-line me-1"></i>Noise Variance</label>
        <input type="number" class="form-control" name="noise_var" value="0.01" min="0.001" max="0.1" step="0.001">
    `,
    deblur_wiener: `
        <label class="form-label"><i class="fas fa-th me-1"></i>Kernel Size</label>
        <input type="number" class="form-control mb-2" name="kernel_size" value="15" min="5" max="50">
        <label class="form-label"><i class="fas fa-chart-line me-1"></i>Noise Variance</label>
        <input type="number" class="form-control" name="noise_var" value="0.001" min="0.0001" max="0.1" step="0.0001">
    `,

    // Morphology
    dilation: `
        <label class="form-label"><i class="fas fa-th me-1"></i>Kernel Size</label>
        <input type="number" class="form-control mb-2" name="kernel_size" value="5" min="3" max="21" step="2">
        <label class="form-label"><i class="fas fa-redo me-1"></i>Iterations</label>
        <input type="number" class="form-control" name="iterations" value="1" min="1" max="10">
    `,
    erosion: `
        <label class="form-label"><i class="fas fa-th me-1"></i>Kernel Size</label>
        <input type="number" class="form-control mb-2" name="kernel_size" value="5" min="3" max="21" step="2">
        <label class="form-label"><i class="fas fa-redo me-1"></i>Iterations</label>
        <input type="number" class="form-control" name="iterations" value="1" min="1" max="10">
    `,
    opening: `
        <label class="form-label"><i class="fas fa-th me-1"></i>Kernel Size</label>
        <input type="number" class="form-control mb-2" name="kernel_size" value="5" min="3" max="21" step="2">
        <label class="form-label"><i class="fas fa-redo me-1"></i>Iterations</label>
        <input type="number" class="form-control" name="iterations" value="1" min="1" max="10">
    `,
    closing: `
        <label class="form-label"><i class="fas fa-th me-1"></i>Kernel Size</label>
        <input type="number" class="form-control mb-2" name="kernel_size" value="5" min="3" max="21" step="2">
        <label class="form-label"><i class="fas fa-redo me-1"></i>Iterations</label>
        <input type="number" class="form-control" name="iterations" value="1" min="1" max="10">
    `,
    morphological_gradient: `
        <label class="form-label"><i class="fas fa-th me-1"></i>Kernel Size</label>
        <input type="number" class="form-control" name="kernel_size" value="5" min="3" max="21" step="2">
    `,
    tophat: `
        <label class="form-label"><i class="fas fa-th me-1"></i>Kernel Size</label>
        <input type="number" class="form-control" name="kernel_size" value="9" min="3" max="31" step="2">
    `,
    blackhat: `
        <label class="form-label"><i class="fas fa-th me-1"></i>Kernel Size</label>
        <input type="number" class="form-control" name="kernel_size" value="9" min="3" max="31" step="2">
    `,

    // Segmentation - Thresholding
    global_threshold: `
        <label class="form-label"><i class="fas fa-sliders-h me-1"></i>Threshold Value</label>
        <input type="number" class="form-control" name="threshold" value="127" min="0" max="255">
    `,
    adaptive_threshold: `
        <label class="form-label"><i class="fas fa-th me-1"></i>Block Size (odd number)</label>
        <input type="number" class="form-control mb-2" name="block_size" value="11" min="3" max="51" step="2">
        <label class="form-label"><i class="fas fa-minus me-1"></i>Constant (C)</label>
        <input type="number" class="form-control" name="C" value="2" min="-20" max="20">
    `,

    // Segmentation - Region-based
    kmeans_segmentation: `
        <label class="form-label"><i class="fas fa-layer-group me-1"></i>Number of Clusters (K)</label>
        <input type="number" class="form-control mb-2" name="k" value="3" min="2" max="16">
        <label class="form-label"><i class="fas fa-redo me-1"></i>Max Iterations</label>
        <input type="number" class="form-control mb-2" name="max_iter" value="100" min="10" max="500">
        <label class="form-label"><i class="fas fa-bullseye me-1"></i>Epsilon</label>
        <input type="number" class="form-control" name="epsilon" value="0.2" min="0.01" max="1" step="0.01">
    `,

    // JPEG
    jpeg_compress: `
        <label class="form-label"><i class="fas fa-file-image me-1"></i>Quality (1-100)</label>
        <input type="number" class="form-control" name="quality" value="90" min="1" max="100">
        <small class="text-muted">Lower = smaller file, less quality</small>
    `
};

// ==================== INITIALIZATION ====================
document.addEventListener("DOMContentLoaded", function () {
    initializeNavigation();
    initializeUploadZone();
    initializePanoramaZone();
    initializeOperations();
    updateOperations();
});

// ==================== NAVIGATION ====================
function initializeNavigation() {
    document.querySelectorAll('.nav-link[data-section]').forEach(link => {
        link.addEventListener('click', function (e) {
            e.preventDefault();
            const section = this.dataset.section;

            // Update nav links
            document.querySelectorAll('.nav-link').forEach(l => l.classList.remove('active'));
            this.classList.add('active');

            // Update sections
            document.querySelectorAll('.content-section').forEach(s => s.classList.remove('active'));
            document.getElementById(`${section}-section`).classList.add('active');
        });
    });
}

// ==================== UPLOAD ZONE ====================
function initializeUploadZone() {
    const uploadZone = document.getElementById('uploadZone');
    const fileInput = document.getElementById('image');
    const previewImage = document.getElementById('previewImage');
    const uploadContent = uploadZone.querySelector('.upload-content');

    uploadZone.addEventListener('click', () => fileInput.click());

    uploadZone.addEventListener('dragover', (e) => {
        e.preventDefault();
        uploadZone.classList.add('dragover');
    });

    uploadZone.addEventListener('dragleave', () => {
        uploadZone.classList.remove('dragover');
    });

    uploadZone.addEventListener('drop', (e) => {
        e.preventDefault();
        uploadZone.classList.remove('dragover');
        if (e.dataTransfer.files.length) {
            fileInput.files = e.dataTransfer.files;
            showPreview(e.dataTransfer.files[0]);
        }
    });

    fileInput.addEventListener('change', function () {
        if (this.files.length) {
            showPreview(this.files[0]);
        }
    });

    function showPreview(file) {
        const reader = new FileReader();
        reader.onload = function (e) {
            previewImage.src = e.target.result;
            previewImage.classList.remove('d-none');
            uploadContent.classList.add('d-none');

            // Store original image for comparison
            localStorage.setItem('originalImage', e.target.result);
        };
        reader.readAsDataURL(file);
    }
}

// ==================== PANORAMA ZONE ====================
function initializePanoramaZone() {
    const panoramaZone = document.getElementById('panoramaZone');
    const fileInput = document.getElementById('panoramaImages');

    if (!panoramaZone || !fileInput) return;

    panoramaZone.addEventListener('click', () => fileInput.click());

    panoramaZone.addEventListener('dragover', (e) => {
        e.preventDefault();
        panoramaZone.classList.add('dragover');
    });

    panoramaZone.addEventListener('dragleave', () => {
        panoramaZone.classList.remove('dragover');
    });

    panoramaZone.addEventListener('drop', (e) => {
        e.preventDefault();
        panoramaZone.classList.remove('dragover');
        if (e.dataTransfer.files.length) {
            fileInput.files = e.dataTransfer.files;
            showPanoramaPreview();
        }
    });

    fileInput.addEventListener('change', showPanoramaPreview);
}

function showPanoramaPreview() {
    const files = document.getElementById('panoramaImages').files;
    const previewDiv = document.getElementById('panoramaPreview');
    previewDiv.innerHTML = '';

    if (files.length < 2) {
        previewDiv.innerHTML = '<p class="text-warning mb-0"><i class="fas fa-exclamation-triangle me-2"></i>Please select at least 2 images</p>';
        return;
    }

    previewDiv.innerHTML = `<p class="text-success w-100 mb-2"><i class="fas fa-check-circle me-2"></i>${files.length} images selected</p>`;

    Array.from(files).forEach((file, index) => {
        const reader = new FileReader();
        reader.onload = function (e) {
            const item = document.createElement('div');
            item.className = 'panorama-preview-item';
            item.innerHTML = `
                <img src="${e.target.result}" alt="Image ${index + 1}">
                <span class="badge bg-primary rounded-pill">${index + 1}</span>
            `;
            previewDiv.appendChild(item);
        };
        reader.readAsDataURL(file);
    });
}

// ==================== OPERATIONS ====================
function initializeOperations() {
    document.getElementById('category').addEventListener('change', updateOperations);
    document.getElementById('operation').addEventListener('change', updateParams);
}

function updateOperations() {
    const category = document.getElementById('category').value;
    const operationSelect = document.getElementById('operation');
    const ops = operations[category] || [];

    operationSelect.innerHTML = ops.map(op =>
        `<option value="${op.value}">${op.label}</option>`
    ).join('');

    updateParams();
}

function updateParams() {
    const operation = document.getElementById('operation').value;
    const paramsDiv = document.getElementById('params');

    if (paramConfigs[operation]) {
        paramsDiv.innerHTML = paramConfigs[operation];
        paramsDiv.style.display = 'block';
    } else {
        paramsDiv.innerHTML = '<p class="text-muted small mb-0"><i class="fas fa-info-circle me-1"></i>No additional parameters required</p>';
        paramsDiv.style.display = 'block';
    }
}

// ==================== UPLOAD IMAGE ====================
document.getElementById("uploadForm").addEventListener("submit", function (e) {
    e.preventDefault();
    const fileInput = document.getElementById("image");

    if (fileInput.files.length === 0) {
        showStatus('uploadStatus', '<i class="fas fa-exclamation-triangle me-1"></i>Please select a file to upload.', 'warning');
        return;
    }

    const formData = new FormData();
    formData.append("image", fileInput.files[0]);

    showLoading(true, 'Uploading image...');

    fetch(`${BACKEND_URL}/upload`, {
        method: "POST",
        body: formData,
    })
        .then(response => response.json())
        .then(data => {
            if (data.filepath) {
                showStatus('uploadStatus', '<i class="fas fa-check-circle me-1"></i>Upload successful! Ready to process.', 'success');
                localStorage.setItem("filepath", data.filepath);
            } else {
                showStatus('uploadStatus', '<i class="fas fa-times-circle me-1"></i>Upload failed: ' + data.error, 'danger');
            }
        })
        .catch(error => {
            console.error("Error:", error);
            showStatus('uploadStatus', '<i class="fas fa-times-circle me-1"></i>Upload error: ' + error.message, 'danger');
        })
        .finally(() => showLoading(false));
});

// ==================== PROCESS IMAGE ====================
document.getElementById("processForm").addEventListener("submit", function (e) {
    e.preventDefault();
    const filepath = localStorage.getItem("filepath");

    if (!filepath) {
        showStatus('uploadStatus', '<i class="fas fa-exclamation-triangle me-1"></i>Please upload an image first!', 'warning');
        return;
    }

    const operation = document.getElementById("operation").value;
    const params = {};

    // Collect all parameters
    document.querySelectorAll("#params input, #params select").forEach(input => {
        if (input.value !== '') {
            if (input.type === "number") {
                params[input.name] = parseFloat(input.value);
            } else {
                params[input.name] = input.value;
            }
        }
    });

    const operationLabel = document.getElementById("operation").selectedOptions[0].text;
    showLoading(true, `Applying ${operationLabel}...`);

    fetch(`${BACKEND_URL}/process`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ filepath, operation, params }),
    })
        .then(response => {
            if (!response.ok) {
                return response.json().then(err => {
                    throw new Error(err.error || "Processing error");
                });
            }
            // Check if it's JSON (for huffman_encode, rle_encode, jpeg_quality_compare) or image
            const contentType = response.headers.get("content-type");
            if (contentType && contentType.includes("application/json")) {
                return response.json();
            }
            return response.blob();
        })
        .then(data => {
            if (data instanceof Blob) {
                displayResult(data, 'resultImage', 'resultPlaceholder', 'downloadBtn');
                showStatus('uploadStatus', `<i class="fas fa-check-circle me-1"></i>${operationLabel} applied successfully!`, 'success');

                // Show compare button
                const compareBtn = document.getElementById('compareBtn');
                if (compareBtn) compareBtn.classList.remove('d-none');
            } else {
                // JSON response (compression info)
                let message = data.message || 'Operation completed!';
                if (data.compression_ratio) {
                    message += `<br><small>Compression Ratio: ${data.compression_ratio}x</small>`;
                }
                if (data.results) {
                    message += '<br><small>Quality comparison results available in console.</small>';
                    console.log('JPEG Quality Comparison:', data.results);
                }
                showStatus('uploadStatus', `<i class="fas fa-check-circle me-1"></i>${message}`, 'success');
            }
        })
        .catch(error => {
            console.error("Error:", error);
            showStatus('uploadStatus', '<i class="fas fa-times-circle me-1"></i>Processing error: ' + error.message, 'danger');
        })
        .finally(() => showLoading(false));
});

// ==================== CREATE PANORAMA ====================
document.getElementById("panoramaForm")?.addEventListener("submit", function (e) {
    e.preventDefault();
    const files = document.getElementById("panoramaImages").files;

    if (files.length < 2) {
        showStatus('panoramaStatus', '<i class="fas fa-exclamation-triangle me-1"></i>Please select at least 2 images!', 'warning');
        return;
    }

    const btn = document.getElementById("panoramaBtn");
    const btnText = document.getElementById("panoramaBtnText");
    const spinner = document.getElementById("panoramaSpinner");

    btn.disabled = true;
    btnText.innerHTML = '<i class="fas fa-spinner fa-spin me-2"></i>Creating Panorama...';
    spinner.classList.remove('d-none');
    showStatus('panoramaStatus', '<i class="fas fa-hourglass-half me-1"></i>Processing images... This may take a moment.', 'info');

    const formData = new FormData();
    Array.from(files).forEach(file => formData.append("images", file));

    fetch(`${BACKEND_URL}/panorama`, {
        method: "POST",
        body: formData,
    })
        .then(response => {
            if (!response.ok) {
                return response.json().then(err => {
                    throw new Error(err.error || "Failed to create panorama");
                });
            }
            return response.blob();
        })
        .then(blob => {
            showStatus('panoramaStatus', '<i class="fas fa-check-circle me-1"></i>Panorama created successfully!', 'success');
            displayResult(blob, 'panoramaResult', 'panoramaPlaceholder', 'downloadPanoramaBtn');
        })
        .catch(error => {
            console.error("Error:", error);
            showStatus('panoramaStatus', '<i class="fas fa-times-circle me-1"></i>Error: ' + error.message, 'danger');
        })
        .finally(() => {
            btn.disabled = false;
            btnText.innerHTML = '<i class="fas fa-wand-magic-sparkles me-2"></i>Create Panorama';
            spinner.classList.add('d-none');
        });
});

// ==================== COMPARE VIEW ====================
document.getElementById('compareBtn')?.addEventListener('click', function () {
    const compareView = document.getElementById('compareView');
    const resultImage = document.getElementById('resultImage');
    const originalImage = localStorage.getItem('originalImage');

    if (compareView.classList.contains('d-none')) {
        // Show compare view
        document.getElementById('originalCompare').src = originalImage;
        document.getElementById('processedCompare').src = resultImage.src;
        compareView.classList.remove('d-none');
        resultImage.classList.add('d-none');
        this.innerHTML = '<i class="fas fa-image me-1"></i>Single View';
    } else {
        // Show single view
        compareView.classList.add('d-none');
        resultImage.classList.remove('d-none');
        this.innerHTML = '<i class="fas fa-columns me-1"></i>Compare';
    }
});

// ==================== HELPER FUNCTIONS ====================
function displayResult(blob, imageId, placeholderId, downloadBtnId) {
    const url = URL.createObjectURL(blob);
    const resultImage = document.getElementById(imageId);
    const placeholder = document.getElementById(placeholderId);
    const downloadBtn = document.getElementById(downloadBtnId);

    if (resultImage) {
        resultImage.src = url;
        resultImage.classList.remove('d-none');
    }
    if (placeholder) {
        placeholder.classList.add('d-none');
    }
    if (downloadBtn) {
        downloadBtn.href = url;
        downloadBtn.classList.remove('d-none');
    }

    // Reset compare view if visible
    const compareView = document.getElementById('compareView');
    if (compareView && !compareView.classList.contains('d-none')) {
        compareView.classList.add('d-none');
        if (resultImage) resultImage.classList.remove('d-none');
        const compareBtn = document.getElementById('compareBtn');
        if (compareBtn) {
            compareBtn.innerHTML = '<i class="fas fa-columns me-1"></i>Compare';
        }
    }

    if (resultImage) {
        resultImage.scrollIntoView({ behavior: "smooth", block: "center" });
    }
}

function showStatus(elementId, message, type) {
    const element = document.getElementById(elementId);
    if (element) {
        element.innerHTML = `<div class="alert alert-${type} mb-0 py-2">${message}</div>`;
    }
}

function showLoading(show, text = 'Processing your image...') {
    const overlay = document.getElementById('loadingOverlay');
    const loadingText = overlay?.querySelector('.loading-text');

    if (loadingText) {
        loadingText.textContent = text;
    }

    if (overlay) {
        if (show) {
            overlay.classList.remove('d-none');
        } else {
            overlay.classList.add('d-none');
        }
    }
}
