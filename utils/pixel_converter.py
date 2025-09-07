"""
Pixel art conversion utilities
"""
import numpy as np
from PIL import Image, ImageDraw
from sklearn.cluster import KMeans
import io
import base64
from multiprocessing import Pool, cpu_count
from concurrent.futures import ThreadPoolExecutor
import functools
from .color_palettes import get_palette

def resize_with_aspect_ratio(image, target_pixels):
    """
    Resize image maintaining aspect ratio based on target pixel count
    """
    width, height = image.size
    aspect_ratio = width / height
    
    # Calculate new dimensions
    if aspect_ratio >= 1:  # Landscape or square
        new_width = int(np.sqrt(target_pixels * aspect_ratio))
        new_height = int(target_pixels / new_width)
    else:  # Portrait
        new_height = int(np.sqrt(target_pixels / aspect_ratio))
        new_width = int(target_pixels / new_height)
    
    # Ensure minimum dimensions
    new_width = max(8, new_width)
    new_height = max(8, new_height)
    
    return image.resize((new_width, new_height), Image.Resampling.LANCZOS)

def quantize_colors_custom(image, num_colors):
    """
    Reduce colors using contrast-maximizing method that eliminates similar colors
    """
    # Convert to numpy array
    img_array = np.array(image)
    original_shape = img_array.shape
    
    # Reshape for processing
    pixels = img_array.reshape(-1, 3).astype(np.float32)
    
    # Get unique colors and their frequencies
    unique_colors, inverse_indices, counts = np.unique(
        pixels.view(np.dtype((np.void, pixels.dtype.itemsize * pixels.shape[1]))),
        return_inverse=True,
        return_counts=True
    )
    unique_colors = unique_colors.view(pixels.dtype).reshape(-1, pixels.shape[1])
    
    # If we already have fewer unique colors than requested, return as-is
    if len(unique_colors) <= num_colors:
        return image
    
    # Use contrast-maximizing selection
    selected_colors = select_contrasting_colors(unique_colors, counts, num_colors)
    
    # Map each pixel to the nearest selected color
    distances = np.sqrt(np.sum((pixels[:, np.newaxis, :] - selected_colors[np.newaxis, :, :]) ** 2, axis=2))
    closest_indices = np.argmin(distances, axis=1)
    new_pixels = selected_colors[closest_indices].astype(np.uint8)
    
    # Reshape back to image
    new_img_array = new_pixels.reshape(original_shape)
    return Image.fromarray(new_img_array)

def select_contrasting_colors(colors, frequencies, num_colors):
    """
    Select colors that maximize contrast by eliminating similar colors
    
    Algorithm:
    1. Start with the most frequent color
    2. Iteratively add colors that are maximally distant from already selected colors
    3. Weight by frequency to preserve important colors
    """
    if len(colors) <= num_colors:
        return colors
    
    # Convert to LAB color space for better perceptual distance
    lab_colors = rgb_to_lab(colors)
    
    selected_indices = []
    
    # Start with the most frequent color
    most_frequent_idx = np.argmax(frequencies)
    selected_indices.append(most_frequent_idx)
    
    # Iteratively select colors that maximize minimum distance to selected colors
    for _ in range(num_colors - 1):
        if len(selected_indices) >= len(colors):
            break
            
        remaining_indices = [i for i in range(len(colors)) if i not in selected_indices]
        if not remaining_indices:
            break
        
        best_idx = None
        best_score = -1
        
        for candidate_idx in remaining_indices:
            # Calculate minimum distance to any selected color
            min_distance = float('inf')
            for selected_idx in selected_indices:
                distance = np.sqrt(np.sum((lab_colors[candidate_idx] - lab_colors[selected_idx]) ** 2))
                min_distance = min(min_distance, distance)
            
            # Weight by frequency (square root to avoid over-weighting)
            frequency_weight = np.sqrt(frequencies[candidate_idx])
            score = min_distance * frequency_weight
            
            if score > best_score:
                best_score = score
                best_idx = candidate_idx
        
        if best_idx is not None:
            selected_indices.append(best_idx)
    
    return colors[selected_indices]

def rgb_to_lab(rgb_colors):
    """
    Convert RGB colors to LAB color space for better perceptual distance calculation
    Simplified conversion for speed
    """
    # Normalize RGB to 0-1
    rgb_normalized = rgb_colors / 255.0
    
    # Convert to XYZ (simplified)
    # This is a simplified conversion - for production you might want more accurate conversion
    xyz = np.zeros_like(rgb_normalized)
    xyz[:, 0] = 0.412453 * rgb_normalized[:, 0] + 0.357580 * rgb_normalized[:, 1] + 0.180423 * rgb_normalized[:, 2]  # X
    xyz[:, 1] = 0.212671 * rgb_normalized[:, 0] + 0.715160 * rgb_normalized[:, 1] + 0.072169 * rgb_normalized[:, 2]  # Y
    xyz[:, 2] = 0.019334 * rgb_normalized[:, 0] + 0.119193 * rgb_normalized[:, 1] + 0.950227 * rgb_normalized[:, 2]  # Z
    
    # Normalize by D65 illuminant
    xyz[:, 0] /= 0.95047
    xyz[:, 1] /= 1.00000
    xyz[:, 2] /= 1.08883
    
    # Convert to LAB (simplified)
    lab = np.zeros_like(xyz)
    
    # Apply cube root transformation
    mask = xyz > 0.008856
    xyz[mask] = np.power(xyz[mask], 1/3)
    xyz[~mask] = 7.787 * xyz[~mask] + 16/116
    
    # Calculate LAB values
    lab[:, 0] = 116 * xyz[:, 1] - 16  # L
    lab[:, 1] = 500 * (xyz[:, 0] - xyz[:, 1])  # A
    lab[:, 2] = 200 * (xyz[:, 1] - xyz[:, 2])  # B
    
    return lab

def quantize_colors_palette(image, palette):
    """
    Reduce colors to specific palette using nearest color mapping (no dithering)
    """
    # Convert image to RGB if not already
    if image.mode != 'RGB':
        image = image.convert('RGB')
    
    # Convert to numpy arrays for vectorized operations
    img_array = np.array(image)
    original_shape = img_array.shape
    pixels = img_array.reshape(-1, 3).astype(np.float32)
    palette_array = np.array(palette, dtype=np.float32)
    
    # Calculate distances from each pixel to each palette color
    # Using broadcasting: pixels[n_pixels, 3] vs palette[n_colors, 3]
    distances = np.sqrt(np.sum((pixels[:, np.newaxis, :] - palette_array[np.newaxis, :, :]) ** 2, axis=2))
    
    # Find the closest palette color for each pixel
    closest_indices = np.argmin(distances, axis=1)
    
    # Map pixels to their closest palette colors
    new_pixels = palette_array[closest_indices].astype(np.uint8)
    
    # Reshape back to image
    new_img_array = new_pixels.reshape(original_shape)
    return Image.fromarray(new_img_array)

def convert_to_grayscale(image):
    """
    Convert image to grayscale
    """
    return image.convert('L').convert('RGB')

def create_true_pixel_art_vectorized(image_data, grid_size, num_colors=16, palette_name='none', grayscale=False):
    """
    Create true pixel art using vectorized operations for maximum speed
    
    Args:
        image_data: PIL Image object
        grid_size: Size of each pixel square (e.g., 8 means 8x8 pixel squares)
        num_colors: Number of colors (used when palette_name is 'custom')
        palette_name: Name of color palette to use ('none' for original colors)
        grayscale: Whether to convert to grayscale
    
    Returns:
        dict with 'image': PIL Image, 'width': int, 'height': int
    """
    # Convert to RGB if needed
    if image_data.mode != 'RGB':
        image_data = image_data.convert('RGB')
    
    # Convert to numpy array for vectorized operations
    img_array = np.array(image_data)
    original_height, original_width = img_array.shape[:2]
    
    # Calculate grid dimensions
    grid_width = original_width // grid_size
    grid_height = original_height // grid_size
    
    # Crop to fit exact grid
    cropped_width = grid_width * grid_size
    cropped_height = grid_height * grid_size
    img_array = img_array[:cropped_height, :cropped_width]
    
    # Reshape into blocks using advanced numpy operations
    # This creates a 6D array: (grid_height, grid_width, grid_size, grid_size, 3)
    blocks = img_array.reshape(
        grid_height, grid_size,
        grid_width, grid_size, 3
    ).transpose(0, 2, 1, 3, 4)
    
    # Calculate average color for each block (vectorized!)
    # Shape: (grid_height, grid_width, 3)
    avg_colors = np.mean(blocks, axis=(2, 3)).astype(np.uint8)
    
    # Apply grayscale conversion to the averaged colors if requested
    if grayscale:
        # Convert to grayscale by taking luminance
        gray_values = 0.299 * avg_colors[:, :, 0] + 0.587 * avg_colors[:, :, 1] + 0.114 * avg_colors[:, :, 2]
        avg_colors = np.stack([gray_values, gray_values, gray_values], axis=2).astype(np.uint8)
    
    # Apply color palette to the averaged colors (much more efficient!)
    if palette_name != 'none':
        # Create a small image from the averaged colors for palette mapping
        avg_colors_img = Image.fromarray(avg_colors)
        
        if palette_name == 'custom':
            # Apply custom color reduction
            avg_colors_img = quantize_colors_custom(avg_colors_img, num_colors)
        else:
            # Apply specific palette
            palette = get_palette(palette_name)
            if palette:
                avg_colors_img = quantize_colors_palette(avg_colors_img, palette)
        
        # Get the quantized colors back as numpy array
        avg_colors = np.array(avg_colors_img)
    
    # Create pixel art by repeating each processed color across its block
    # Shape: (grid_height * grid_size, grid_width * grid_size, 3)
    pixel_art_array = np.repeat(
        np.repeat(avg_colors, grid_size, axis=0), 
        grid_size, axis=1
    )
    
    # Convert back to PIL Image
    final_pixel_art = Image.fromarray(pixel_art_array)
    
    return {
        'image': final_pixel_art,
        'width': grid_width,
        'height': grid_height,
        'pixel_size': grid_size
    }

def process_block_chunk(args):
    """
    Process a chunk of blocks for multiprocessing
    """
    img_array, blocks_info, grid_size = args
    results = []
    
    for grid_y, grid_x in blocks_info:
        # Define the region coordinates
        left = grid_x * grid_size
        top = grid_y * grid_size
        right = left + grid_size
        bottom = top + grid_size
        
        # Extract block and calculate average color
        block = img_array[top:bottom, left:right]
        avg_color = np.mean(block, axis=(0, 1)).astype(np.uint8)
        results.append((grid_y, grid_x, tuple(avg_color)))
    
    return results

def create_true_pixel_art_multicore(image_data, grid_size, num_colors=16, palette_name='none', grayscale=False):
    """
    Create true pixel art using multicore processing for large images
    
    Args:
        image_data: PIL Image object
        grid_size: Size of each pixel square (e.g., 8 means 8x8 pixel squares)
        num_colors: Number of colors (used when palette_name is 'custom')
        palette_name: Name of color palette to use
        grayscale: Whether to convert to grayscale
    
    Returns:
        dict with 'image': PIL Image, 'width': int, 'height': int
    """
    # Convert to RGB if needed
    if image_data.mode != 'RGB':
        image_data = image_data.convert('RGB')
    
    # Apply grayscale if requested
    if grayscale:
        image_data = convert_to_grayscale(image_data)
    
    # Convert to numpy array
    img_array = np.array(image_data)
    original_height, original_width = img_array.shape[:2]
    
    # Calculate grid dimensions
    grid_width = original_width // grid_size
    grid_height = original_height // grid_size
    
    # Create list of all block coordinates
    all_blocks = [(y, x) for y in range(grid_height) for x in range(grid_width)]
    
    # Split blocks into chunks for multiprocessing
    num_cores = min(cpu_count(), 8)  # Limit to 8 cores max
    chunk_size = max(1, len(all_blocks) // num_cores)
    chunks = [all_blocks[i:i + chunk_size] for i in range(0, len(all_blocks), chunk_size)]
    
    # Prepare arguments for each process
    process_args = [(img_array, chunk, grid_size) for chunk in chunks]
    
    # Process chunks in parallel
    with ThreadPoolExecutor(max_workers=num_cores) as executor:
        chunk_results = list(executor.map(process_block_chunk, process_args))
    
    # Flatten results
    all_results = []
    for chunk_result in chunk_results:
        all_results.extend(chunk_result)
    
    # Create pixel art image
    pixel_art_width = grid_width * grid_size
    pixel_art_height = grid_height * grid_size
    pixel_art_array = np.zeros((pixel_art_height, pixel_art_width, 3), dtype=np.uint8)
    
    # Create averaged colors array for efficient palette processing
    avg_colors_array = np.zeros((grid_height, grid_width, 3), dtype=np.uint8)
    
    # Fill in the averaged colors
    for grid_y, grid_x, avg_color in all_results:
        avg_colors_array[grid_y, grid_x] = avg_color
    
    # Apply grayscale conversion to the averaged colors if requested
    if grayscale:
        # Convert to grayscale by taking luminance
        gray_values = 0.299 * avg_colors_array[:, :, 0] + 0.587 * avg_colors_array[:, :, 1] + 0.114 * avg_colors_array[:, :, 2]
        avg_colors_array = np.stack([gray_values, gray_values, gray_values], axis=2).astype(np.uint8)
    
    # Apply color palette to the averaged colors
    if palette_name != 'none':
        # Create a small image from the averaged colors for palette mapping
        avg_colors_img = Image.fromarray(avg_colors_array)
        
        if palette_name == 'custom':
            # Apply custom color reduction
            avg_colors_img = quantize_colors_custom(avg_colors_img, num_colors)
        else:
            # Apply specific palette
            palette = get_palette(palette_name)
            if palette:
                avg_colors_img = quantize_colors_palette(avg_colors_img, palette)
        
        # Get the quantized colors back as numpy array
        avg_colors_array = np.array(avg_colors_img)
    
    # Create pixel art by repeating each processed color across its block
    pixel_art_array = np.repeat(
        np.repeat(avg_colors_array, grid_size, axis=0), 
        grid_size, axis=1
    )
    
    # Convert to PIL Image
    final_pixel_art = Image.fromarray(pixel_art_array)
    
    return {
        'image': final_pixel_art,
        'width': grid_width,
        'height': grid_height,
        'pixel_size': grid_size
    }

def create_true_pixel_art(image_data, grid_size, num_colors=16, palette_name='none', grayscale=False):
    """
    Create true pixel art with automatic optimization based on image size
    """
    # Choose the best method based on image size and grid size
    total_pixels = image_data.size[0] * image_data.size[1]
    total_blocks = (image_data.size[0] // grid_size) * (image_data.size[1] // grid_size)
    
    # For small images or large grid sizes, use vectorized approach
    if total_blocks < 10000 or grid_size > 16:
        return create_true_pixel_art_vectorized(image_data, grid_size, num_colors, palette_name, grayscale)
    # For large images with small grid sizes, use multicore
    else:
        return create_true_pixel_art_multicore(image_data, grid_size, num_colors, palette_name, grayscale)

def create_pixel_art(image_data, grid_density=32, num_colors=16, palette_name='none', grayscale=False):
    """
    Main function to convert image to pixel art
    
    Args:
        image_data: PIL Image object
        grid_density: Size of each pixel square (e.g., 8 means 8x8 pixel squares)
        num_colors: Number of colors (used when palette_name is 'custom')
        palette_name: Name of color palette to use
        grayscale: Whether to convert to grayscale
    
    Returns:
        dict with 'image': PIL Image, 'width': int, 'height': int
    """
    # Use the grid_density as pixel size directly
    pixel_size = max(4, min(64, grid_density))  # Clamp between 4 and 64
    
    result = create_true_pixel_art(
        image_data, 
        pixel_size, 
        num_colors, 
        palette_name, 
        grayscale
    )
    
    return {
        'image': result['image'],
        'width': result['width'],
        'height': result['height']
    }

def image_to_base64(image):
    """
    Convert PIL image to base64 string for web display
    """
    buffer = io.BytesIO()
    image.save(buffer, format='PNG')
    img_str = base64.b64encode(buffer.getvalue()).decode()
    return f"data:image/png;base64,{img_str}"

def create_svg(pixel_art_result, pixel_size=10):
    """
    Create SVG representation of pixel art
    
    Args:
        pixel_art_result: Result from create_pixel_art function
        pixel_size: Size of each pixel in the SVG
    
    Returns:
        SVG string
    """
    image = pixel_art_result['image']
    width = pixel_art_result['width']
    height = pixel_art_result['height']
    
    svg_width = width * pixel_size
    svg_height = height * pixel_size
    
    svg_content = f'''<?xml version="1.0" encoding="UTF-8"?>
<svg width="{svg_width}" height="{svg_height}" xmlns="http://www.w3.org/2000/svg">
'''
    
    # Convert image to numpy array for pixel access
    img_array = np.array(image)
    img_height, img_width = img_array.shape[:2]
    
    # Calculate the size of each logical pixel in the image
    pixel_width = img_width // width if width > 0 else 1
    pixel_height = img_height // height if height > 0 else 1
    
    for grid_y in range(height):
        for grid_x in range(width):
            # Sample from the center of each grid cell
            img_x = min(grid_x * pixel_width + pixel_width // 2, img_width - 1)
            img_y = min(grid_y * pixel_height + pixel_height // 2, img_height - 1)
            
            r, g, b = img_array[img_y, img_x]
            color = f"rgb({r},{g},{b})"
            svg_x = grid_x * pixel_size
            svg_y = grid_y * pixel_size
            
            svg_content += f'  <rect x="{svg_x}" y="{svg_y}" width="{pixel_size}" height="{pixel_size}" fill="{color}"/>\n'
    
    svg_content += '</svg>'
    return svg_content
