"""
Color palettes for pixel art conversion
"""

# Game Boy original green palette
GAME_BOY = [
    (15, 56, 15),    # Dark green
    (48, 98, 48),    # Medium dark green
    (139, 172, 15),  # Medium light green
    (155, 188, 15)   # Light green
]

# NES palette (simplified 16 colors)
NES = [
    (124, 124, 124), (0, 0, 252), (0, 0, 188), (68, 40, 188),
    (148, 0, 132), (168, 0, 32), (168, 16, 0), (136, 20, 0),
    (80, 48, 0), (0, 120, 0), (0, 104, 0), (0, 88, 0),
    (0, 64, 88), (0, 0, 0), (0, 0, 0), (0, 0, 0)
]

# Commodore 64 palette
COMMODORE_64 = [
    (0, 0, 0), (255, 255, 255), (136, 57, 50), (103, 182, 189),
    (139, 63, 150), (85, 160, 73), (64, 49, 141), (191, 206, 114),
    (139, 84, 41), (87, 66, 0), (184, 105, 98), (80, 80, 80),
    (120, 120, 120), (148, 224, 137), (120, 105, 196), (159, 159, 159)
]

# CGA palette
CGA = [
    (0, 0, 0), (0, 0, 170), (0, 170, 0), (0, 170, 170),
    (170, 0, 0), (170, 0, 170), (170, 85, 0), (170, 170, 170),
    (85, 85, 85), (85, 85, 255), (85, 255, 85), (85, 255, 255),
    (255, 85, 85), (255, 85, 255), (255, 255, 85), (255, 255, 255)
]

# Grayscale palette (8 shades)
GRAYSCALE = [
    (0, 0, 0), (36, 36, 36), (72, 72, 72), (109, 109, 109),
    (145, 145, 145), (182, 182, 182), (218, 218, 218), (255, 255, 255)
]

PALETTES = {
    'game_boy': GAME_BOY,
    'nes': NES,
    'commodore_64': COMMODORE_64,
    'cga': CGA,
    'grayscale': GRAYSCALE,
    'custom': None  # Will be generated dynamically
}

def get_palette_names():
    """Return list of available palette names"""
    return list(PALETTES.keys())

def get_palette(name):
    """Get palette by name"""
    return PALETTES.get(name, None)
