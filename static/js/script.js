/**
 * Pixel Art Converter - Frontend JavaScript
 */

class PixelArtConverter {
    constructor() {
        this.sessionId = null;
        this.debounceTimer = null;
        this.debounceDelay = 500; // 500ms debounce
        
        this.initializeElements();
        this.bindEvents();
        this.loadPalettes();
    }

    initializeElements() {
        // Upload elements
        this.uploadSection = document.getElementById('uploadSection');
        this.uploadArea = document.getElementById('uploadArea');
        this.fileInput = document.getElementById('fileInput');
        this.browseBtn = document.getElementById('browseBtn');

        // Main interface
        this.mainInterface = document.getElementById('mainInterface');

        // Control elements
        this.gridDensity = document.getElementById('gridDensity');
        this.gridDensityValue = document.getElementById('gridDensityValue');
        this.colorPalette = document.getElementById('colorPalette');
        this.colorCount = document.getElementById('colorCount');
        this.colorCountValue = document.getElementById('colorCountValue');
        this.colorCountGroup = document.getElementById('colorCountGroup');
        this.grayscaleToggle = document.getElementById('grayscaleToggle');

        // Preview elements
        this.originalImage = document.getElementById('originalImage');
        this.pixelArtImage = document.getElementById('pixelArtImage');
        this.originalInfo = document.getElementById('originalInfo');
        this.pixelArtInfo = document.getElementById('pixelArtInfo');
        this.loadingOverlay = document.getElementById('loadingOverlay');

        // Download buttons
        this.downloadPNG = document.getElementById('downloadPNG');
        this.downloadSVG = document.getElementById('downloadSVG');
        this.newImageBtn = document.getElementById('newImageBtn');

        // Toast and loading
        this.toast = document.getElementById('toast');
        this.toastText = document.getElementById('toastText');
        this.toastClose = document.getElementById('toastClose');
        this.loadingIndicator = document.getElementById('loadingIndicator');
    }

    bindEvents() {
        // File upload events
        this.uploadArea.addEventListener('click', () => this.fileInput.click());
        this.browseBtn.addEventListener('click', (e) => {
            e.stopPropagation();
            this.fileInput.click();
        });
        this.fileInput.addEventListener('change', (e) => this.handleFileSelect(e));

        // Drag and drop events
        this.uploadArea.addEventListener('dragover', (e) => this.handleDragOver(e));
        this.uploadArea.addEventListener('dragleave', (e) => this.handleDragLeave(e));
        this.uploadArea.addEventListener('drop', (e) => this.handleDrop(e));

        // Control events
        this.gridDensity.addEventListener('input', () => this.handleParameterChange());
        this.colorCount.addEventListener('input', () => this.handleParameterChange());
        this.colorPalette.addEventListener('change', () => this.handlePaletteChange());
        this.grayscaleToggle.addEventListener('change', () => this.handleParameterChange());

        // Download events
        this.downloadPNG.addEventListener('click', () => this.downloadImage('png'));
        this.downloadSVG.addEventListener('click', () => this.downloadImage('svg'));
        this.newImageBtn.addEventListener('click', () => this.resetToUpload());

        // Toast close
        this.toastClose.addEventListener('click', () => this.hideToast());

        // Update slider values
        this.gridDensity.addEventListener('input', () => {
            this.gridDensityValue.textContent = this.gridDensity.value;
        });
        this.colorCount.addEventListener('input', () => {
            this.colorCountValue.textContent = this.colorCount.value;
        });
    }

    async loadPalettes() {
        try {
            const response = await fetch('/api/palettes');
            const data = await response.json();
            
            // Clear existing options except custom
            const customOption = this.colorPalette.querySelector('option[value="custom"]');
            this.colorPalette.innerHTML = '';
            this.colorPalette.appendChild(customOption);
            
            // Add palette options
            data.palettes.forEach(palette => {
                if (palette !== 'custom') {
                    const option = document.createElement('option');
                    option.value = palette;
                    option.textContent = this.formatPaletteName(palette);
                    this.colorPalette.appendChild(option);
                }
            });
        } catch (error) {
            console.error('Error loading palettes:', error);
        }
    }

    formatPaletteName(name) {
        return name.split('_').map(word => 
            word.charAt(0).toUpperCase() + word.slice(1)
        ).join(' ');
    }

    handleDragOver(e) {
        e.preventDefault();
        this.uploadArea.classList.add('dragover');
    }

    handleDragLeave(e) {
        e.preventDefault();
        this.uploadArea.classList.remove('dragover');
    }

    handleDrop(e) {
        e.preventDefault();
        this.uploadArea.classList.remove('dragover');
        
        const files = e.dataTransfer.files;
        if (files.length > 0) {
            this.processFile(files[0]);
        }
    }

    handleFileSelect(e) {
        const file = e.target.files[0];
        if (file) {
            this.processFile(file);
        }
    }

    async processFile(file) {
        // Validate file type
        if (!file.type.startsWith('image/')) {
            this.showToast('Please select a valid image file.');
            return;
        }

        this.showLoading();

        try {
            const formData = new FormData();
            formData.append('image', file);

            const response = await fetch('/api/upload', {
                method: 'POST',
                body: formData
            });

            if (!response.ok) {
                throw new Error(`HTTP error! status: ${response.status}`);
            }

            const data = await response.json();
            
            if (data.error) {
                throw new Error(data.error);
            }

            this.sessionId = data.session_id;
            this.displayImages(data);
            this.showMainInterface();
            
        } catch (error) {
            console.error('Upload error:', error);
            this.showToast(`Error uploading image: ${error.message}`);
        } finally {
            this.hideLoading();
        }
    }

    displayImages(data) {
        // Display original image
        this.originalImage.src = data.original_image;
        this.originalInfo.textContent = 
            `${data.dimensions.original.width} × ${data.dimensions.original.height}`;

        // Display pixel art
        this.pixelArtImage.src = data.pixel_art;
        this.pixelArtInfo.textContent = 
            `${data.dimensions.pixel_art.width} × ${data.dimensions.pixel_art.height}`;

        // Images are now displayed in the main interface
    }

    showMainInterface() {
        this.uploadSection.style.display = 'none';
        this.mainInterface.style.display = 'grid';
        this.handlePaletteChange(); // Update color count visibility
    }

    resetToUpload() {
        this.uploadSection.style.display = 'flex';
        this.mainInterface.style.display = 'none';
        this.sessionId = null;
        this.fileInput.value = '';
    }

    handlePaletteChange() {
        const isCustom = this.colorPalette.value === 'custom';
        this.colorCountGroup.style.display = isCustom ? 'block' : 'none';
        this.handleParameterChange();
    }

    handleParameterChange() {
        if (!this.sessionId) return;

        // Clear existing timer
        if (this.debounceTimer) {
            clearTimeout(this.debounceTimer);
        }

        // Set new timer
        this.debounceTimer = setTimeout(() => {
            this.convertImage();
        }, this.debounceDelay);
    }

    async convertImage() {
        if (!this.sessionId) return;

        this.showPixelArtLoading();

        try {
            const params = {
                session_id: this.sessionId,
                grid_density: parseInt(this.gridDensity.value),
                num_colors: parseInt(this.colorCount.value),
                palette_name: this.colorPalette.value,
                grayscale: this.grayscaleToggle.checked
            };

            const response = await fetch('/api/convert', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify(params)
            });

            if (!response.ok) {
                throw new Error(`HTTP error! status: ${response.status}`);
            }

            const data = await response.json();
            
            if (data.error) {
                throw new Error(data.error);
            }

            // Update pixel art image
            this.pixelArtImage.src = data.pixel_art;
            this.pixelArtInfo.textContent = 
                `${data.dimensions.width} × ${data.dimensions.height}`;

        } catch (error) {
            console.error('Conversion error:', error);
            this.showToast(`Error converting image: ${error.message}`);
        } finally {
            this.hidePixelArtLoading();
        }
    }

    async downloadImage(format) {
        if (!this.sessionId) {
            this.showToast('No image to download');
            return;
        }

        try {
            const response = await fetch(`/api/download/${format}/${this.sessionId}`);
            
            if (!response.ok) {
                throw new Error(`HTTP error! status: ${response.status}`);
            }

            // Create download link
            const blob = await response.blob();
            const url = window.URL.createObjectURL(blob);
            const a = document.createElement('a');
            a.href = url;
            a.download = `pixel_art.${format}`;
            document.body.appendChild(a);
            a.click();
            window.URL.revokeObjectURL(url);
            document.body.removeChild(a);

        } catch (error) {
            console.error('Download error:', error);
            this.showToast(`Error downloading image: ${error.message}`);
        }
    }

    showLoading() {
        this.loadingIndicator.style.display = 'flex';
    }

    hideLoading() {
        this.loadingIndicator.style.display = 'none';
    }

    showPixelArtLoading() {
        this.loadingOverlay.style.display = 'flex';
    }

    hidePixelArtLoading() {
        this.loadingOverlay.style.display = 'none';
    }

    showToast(message, type = 'error') {
        this.toastText.textContent = message;
        this.toast.className = `toast toast-${type}`;
        this.toast.style.display = 'flex';
        
        // Auto-hide after 5 seconds
        setTimeout(() => {
            this.hideToast();
        }, 5000);
    }

    hideToast() {
        this.toast.style.display = 'none';
    }
}

// Initialize the application when DOM is loaded
document.addEventListener('DOMContentLoaded', () => {
    new PixelArtConverter();
});
