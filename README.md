# 🎮 Pixel Art Converter

A beautiful web application that transforms your images into retro pixel art masterpieces! Upload any image and convert it to pixel art with customizable parameters including grid density, color palettes, and grayscale mode.

## ✨ Features

- **🖼️ Image Upload**: Drag & drop or browse to upload images (JPG, PNG, GIF, WebP)
- **🎛️ Real-time Controls**: 
  - Grid density slider (8x8 to 128x128 equivalent)
  - Color palette selection (Game Boy, NES, Commodore 64, CGA, Custom)
  - Custom color count (2-64 colors)
  - Grayscale/Color mode toggle
- **🎨 Retro Gaming Palettes**: 
  - Game Boy (4-color green)
  - NES (16-color classic)
  - Commodore 64 (16-color)
  - CGA (16-color IBM)
  - Grayscale (8 shades)
- **📥 Download Options**: Export as PNG or SVG
- **⚡ Live Preview**: Auto-refresh when parameters change
- **📱 Responsive Design**: Works on desktop and mobile

## 🚀 Quick Start

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the Application**:
   ```bash
   python app.py
   ```

3. **Open Browser**:
   Navigate to `http://localhost:5000`

4. **Start Converting**:
   - Upload an image
   - Adjust parameters with the sliders
   - Watch the real-time preview
   - Download your pixel art!

## 🏗️ Project Structure

```
pixels/
├── app.py                 # Flask backend server
├── requirements.txt       # Python dependencies
├── templates/
│   └── index.html        # Main HTML template
├── static/
│   ├── css/
│   │   └── style.css     # Styling
│   ├── js/
│   │   └── script.js     # Frontend JavaScript
│   └── uploads/          # Temporary file storage
└── utils/
    ├── pixel_converter.py # Core conversion logic
    └── color_palettes.py  # Retro gaming palettes
```

## 🎨 How It Works

1. **Image Processing**: Uses PIL (Pillow) for image manipulation
2. **Grid Conversion**: Resizes images while maintaining aspect ratio
3. **Color Quantization**: 
   - K-means clustering for custom color counts
   - Palette-based quantization for retro gaming colors
4. **Real-time Updates**: Debounced AJAX calls for smooth parameter changes
5. **Export Options**: 
   - PNG: Raster format for general use
   - SVG: Vector format for scalable output

## 🎯 Color Palettes

### Game Boy
Classic 4-color green palette that defined portable gaming
- Perfect for that nostalgic handheld look

### NES 
16-color palette from the Nintendo Entertainment System
- Authentic 8-bit home console aesthetic

### Commodore 64
16-color palette from the legendary home computer
- Distinctive color range of the C64 era

### CGA
16-color IBM Color Graphics Adapter palette
- Early PC gaming nostalgia

### Custom
Choose your own color count (2-64 colors)
- Full control over color reduction

## 🛠️ Technical Details

- **Backend**: Python Flask with PIL for image processing
- **Frontend**: Vanilla HTML/CSS/JavaScript
- **Image Processing**: Advanced algorithms for optimal pixel art conversion
- **Performance**: Debounced updates and efficient file handling
- **Responsive**: Mobile-friendly interface

## 📋 Requirements

- Python 3.7+
- Flask 2.3.3
- Pillow 10.0.1
- NumPy 1.24.3
- scikit-learn 1.3.0
- flask-cors 4.0.0

## 🎮 Perfect For

- Game developers creating pixel art assets
- Artists exploring retro aesthetics  
- Anyone wanting to add a nostalgic touch to photos
- Creating scalable pixel art with SVG export
- Learning about image processing and color quantization

## 🌟 Future Enhancements

- Custom palette creation
- Batch processing
- Animation support (GIF pixel art)
- More retro gaming palettes
- Advanced dithering options

---

**Made with ❤️ for pixel art enthusiasts and retro gaming fans!**
