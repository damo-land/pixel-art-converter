"""
Flask backend for Pixel Art Converter
"""
import os
import io
import base64
from flask import Flask, render_template, request, jsonify, send_file
from flask_cors import CORS
from PIL import Image
from utils.pixel_converter import create_pixel_art, image_to_base64, create_svg
from utils.color_palettes import get_palette_names
import tempfile
import uuid
import threading
from concurrent.futures import ThreadPoolExecutor
import time

app = Flask(__name__)
CORS(app)

# Configure upload folder
UPLOAD_FOLDER = 'static/uploads'
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# Store processed images temporarily
processed_images = {}

# Thread pool for async processing
executor = ThreadPoolExecutor(max_workers=4)

@app.route('/')
def index():
    """Main page"""
    return render_template('index.html')

@app.route('/gradient-editor')
def gradient_editor():
    """Gradient editor for fine-tuning cosmic effects"""
    return render_template('gradient-editor.html')

@app.route('/api/palettes')
def get_palettes():
    """Get available color palettes"""
    return jsonify({
        'palettes': get_palette_names()
    })

@app.route('/api/upload', methods=['POST'])
def upload_image():
    """Handle image upload"""
    try:
        if 'image' not in request.files:
            return jsonify({'error': 'No image file provided'}), 400
        
        file = request.files['image']
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        # Generate unique session ID
        session_id = str(uuid.uuid4())
        
        # Read and process image
        image_data = Image.open(file.stream)
        
        # Store original image
        processed_images[session_id] = {
            'original': image_data.copy(),
            'current_result': None
        }
        
        # Create initial pixel art with default settings
        result = create_pixel_art(
            image_data,
            grid_density=32,
            num_colors=16,
            palette_name='custom',
            grayscale=False
        )
        
        processed_images[session_id]['current_result'] = result
        
        # Convert to base64 for display
        original_b64 = image_to_base64(image_data)
        pixel_art_b64 = image_to_base64(result['image'])
        
        return jsonify({
            'session_id': session_id,
            'original_image': original_b64,
            'pixel_art': pixel_art_b64,
            'dimensions': {
                'original': {'width': image_data.width, 'height': image_data.height},
                'pixel_art': {'width': result['width'], 'height': result['height']}
            }
        })
        
    except Exception as e:
        return jsonify({'error': f'Error processing image: {str(e)}'}), 500

@app.route('/api/convert', methods=['POST'])
def convert_image():
    """Convert image with new parameters"""
    try:
        start_time = time.time()
        
        data = request.get_json()
        session_id = data.get('session_id')
        
        if not session_id or session_id not in processed_images:
            return jsonify({'error': 'Invalid session ID'}), 400
        
        # Get parameters
        grid_density = int(data.get('grid_density', 32))
        num_colors = int(data.get('num_colors', 16))
        palette_name = data.get('palette_name', 'custom')
        grayscale = bool(data.get('grayscale', False))
        
        # Get original image
        original_image = processed_images[session_id]['original']
        
        print(f"Starting conversion: {original_image.size}, grid_size={grid_density}, colors={num_colors}")
        
        # Create pixel art with new parameters
        conversion_start = time.time()
        result = create_pixel_art(
            original_image,
            grid_density=grid_density,
            num_colors=num_colors,
            palette_name=palette_name,
            grayscale=grayscale
        )
        conversion_time = time.time() - conversion_start
        
        # Store result
        processed_images[session_id]['current_result'] = result
        
        # Convert to base64
        b64_start = time.time()
        pixel_art_b64 = image_to_base64(result['image'])
        b64_time = time.time() - b64_start
        
        total_time = time.time() - start_time
        
        print(f"Conversion completed in {conversion_time:.2f}s, base64 in {b64_time:.2f}s, total {total_time:.2f}s")
        
        return jsonify({
            'pixel_art': pixel_art_b64,
            'dimensions': {
                'width': result['width'],
                'height': result['height']
            },
            'processing_time': round(total_time, 2)
        })
        
    except Exception as e:
        print(f"Error in conversion: {str(e)}")
        return jsonify({'error': f'Error converting image: {str(e)}'}), 500

@app.route('/api/download/<format_type>/<session_id>')
def download_image(format_type, session_id):
    """Download processed image"""
    try:
        if session_id not in processed_images:
            return jsonify({'error': 'Invalid session ID'}), 400
        
        result = processed_images[session_id]['current_result']
        if not result:
            return jsonify({'error': 'No processed image found'}), 400
        
        if format_type == 'png':
            # Create PNG
            img_buffer = io.BytesIO()
            result['image'].save(img_buffer, format='PNG')
            img_buffer.seek(0)
            
            return send_file(
                img_buffer,
                mimetype='image/png',
                as_attachment=True,
                download_name='pixel_art.png'
            )
            
        elif format_type == 'svg':
            # Create SVG
            svg_content = create_svg(result, pixel_size=10)
            svg_buffer = io.BytesIO(svg_content.encode('utf-8'))
            svg_buffer.seek(0)
            
            return send_file(
                svg_buffer,
                mimetype='image/svg+xml',
                as_attachment=True,
                download_name='pixel_art.svg'
            )
        
        else:
            return jsonify({'error': 'Invalid format type'}), 400
            
    except Exception as e:
        return jsonify({'error': f'Error downloading image: {str(e)}'}), 500

@app.route('/api/cleanup/<session_id>', methods=['DELETE'])
def cleanup_session(session_id):
    """Clean up session data"""
    if session_id in processed_images:
        del processed_images[session_id]
    return jsonify({'success': True})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
