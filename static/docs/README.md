# 🌌 Cosmic Glassmorphism Package

Advanced dynamic cosmic glassmorphism with cursor-tracking light sources and multi-layer glass reflections.

## ✨ Features

- **🎯 Cursor-Tracking Light Sources** - Interactive lighting that follows mouse position
- **🔮 Multi-Layer Glass Physics** - Three-layer reflection system with realistic caustics
- **🌈 Dynamic Aura System** - Multiple gradient layers with random intensity patterns
- **⚡ Performance Optimized** - Hardware acceleration and optimized blur levels
- **📱 Responsive Design** - Scales appropriately for all screen sizes
- **♿ Accessibility** - Reduced motion support and proper contrast

## 🚀 Quick Start

### 1. Include the CSS

```html
<link rel="stylesheet" href="css/glassmorphism.css" />
```

### 2. Include the JavaScript (Optional - for cursor tracking)

```html
<script src="js/cursor-light.js"></script>
```

### 3. Add Glass Elements

```html
<div
  class="glass"
  data-aura="cosmic-blue"
  data-intensity="0.8"
  data-size="large"
  data-cursor-tracking="true"
>
  <div class="glass-content">
    <h2 class="glass-title">Your Title</h2>
    <p class="glass-text">Your content here</p>
  </div>
</div>
```

## 🎨 Usage Examples

### Basic Glass Panel

```html
<div class="glass">
  <div class="glass-content">
    <h2 class="glass-title">Basic Glass</h2>
    <p class="glass-text">Simple glassmorphism effect</p>
  </div>
</div>
```

### Cosmic Blue Aura

```html
<div class="glass" data-aura="cosmic-blue" data-intensity="0.8">
  <div class="glass-content">
    <h2 class="glass-title">Cosmic Blue</h2>
    <p class="glass-text">With blue cosmic aura</p>
  </div>
</div>
```

### Large Purple Aura with Cursor Tracking

```html
<div
  class="glass"
  data-aura="cosmic-purple"
  data-intensity="1.0"
  data-size="large"
  data-cursor-tracking="true"
>
  <div class="glass-content">
    <h2 class="glass-title">Interactive Purple</h2>
    <p class="glass-text">Tracks your cursor!</p>
  </div>
</div>
```

### Multiple Aura Colors

```html
<!-- Green Aura -->
<div class="glass" data-aura="cosmic-green" data-intensity="0.7">
  <div class="glass-content">
    <h2 class="glass-title">Green Aura</h2>
  </div>
</div>

<!-- Orange Aura -->
<div class="glass" data-aura="cosmic-orange" data-intensity="0.6">
  <div class="glass-content">
    <h2 class="glass-title">Orange Aura</h2>
  </div>
</div>
```

## 🎛️ Configuration Options

### Data Attributes

| Attribute              | Values                                                          | Description            |
| ---------------------- | --------------------------------------------------------------- | ---------------------- |
| `data-aura`            | `cosmic-blue`, `cosmic-purple`, `cosmic-green`, `cosmic-orange` | Aura color theme       |
| `data-intensity`       | `0.3`, `0.5`, `0.7`, `0.8`, `1.0`                               | Aura intensity/opacity |
| `data-size`            | `small`, `medium`, `large`, `xlarge`                            | Aura size multiplier   |
| `data-cursor-tracking` | `true`, `false`                                                 | Enable cursor tracking |

### CSS Custom Properties

You can customize the appearance by overriding CSS custom properties:

```css
:root {
  /* Cosmic colors */
  --cosmic-blue: 0, 124, 240;
  --cosmic-purple: 139, 92, 246;
  --cosmic-green: 34, 197, 94;
  --cosmic-orange: 255, 159, 10;

  /* Glass effects */
  --bg-glass: rgba(255, 255, 255, 0.09);
  --bg-glass-hover: rgba(255, 255, 255, 0.12);
  --border-glass: rgba(255, 255, 255, 0.15);

  /* Blur levels */
  --blur-light: blur(8px);
  --blur-medium: blur(12px);
  --blur-heavy: blur(16px);
  --blur-ultra: blur(20px);
}
```

## 🎨 Aura Color Themes

### Cosmic Blue

- Primary: `rgba(0, 124, 240, opacity)`
- Secondary: `rgba(139, 92, 246, opacity)`
- Animation: 18s cycle with steady peaks

### Cosmic Purple

- Primary: `rgba(139, 92, 246, opacity)`
- Secondary: `rgba(236, 72, 153, opacity)`
- Animation: 20s cycle with medium intensity

### Cosmic Green

- Primary: `rgba(34, 197, 94, opacity)`
- Secondary: `rgba(6, 182, 212, opacity)`
- Animation: 22s cycle with sparkle pattern

### Cosmic Orange

- Primary: `rgba(255, 159, 10, opacity)`
- Secondary: `rgba(255, 99, 71, opacity)`
- Animation: 18s cycle with energetic bursts

## 🔧 JavaScript API

### Cursor Light Tracker

```javascript
// Initialize with default options
const tracker = new CursorLightTracker();

// Initialize with custom options
const tracker = new CursorLightTracker({
  smoothing: 0.1, // Smoother following
  updateInterval: 8, // Higher FPS
  selector: ".my-glass", // Custom selector
  autoInit: false, // Manual initialization
});

// Control methods
tracker.enable(); // Enable tracking
tracker.disable(); // Disable tracking
tracker.setSmoothness(0.2); // Adjust smoothness
tracker.destroy(); // Clean up
```

### Global Controls

- **Press 'L' key** to toggle cursor tracking on/off
- **Automatic fallback** to center position when mouse leaves window

## 🎯 Advanced Usage

### Custom Aura Colors

```css
:root {
  --cosmic-custom: 255, 0, 128; /* Custom color */
}

.glass[data-aura="custom"]::before {
  background: radial-gradient(
    ellipse 90% 110% at var(--glass-light-x) var(--glass-light-y),
    rgba(var(--cosmic-custom), var(--aura-opacity)) 0%,
    transparent 80%
  );
}
```

### Multiple Glass Elements

```html
<div class="glass-container">
  <div class="glass" data-aura="cosmic-blue" data-intensity="0.8">
    <div class="glass-content">Panel 1</div>
  </div>
  <div class="glass" data-aura="cosmic-purple" data-intensity="0.6">
    <div class="glass-content">Panel 2</div>
  </div>
  <div class="glass" data-aura="cosmic-green" data-intensity="0.7">
    <div class="glass-content">Panel 3</div>
  </div>
</div>
```

## 📱 Responsive Design

The package automatically adapts to different screen sizes:

- **Desktop**: Full effects with all animations
- **Tablet**: Reduced aura sizes and blur levels
- **Mobile**: Optimized performance with simplified effects
- **Reduced Motion**: Respects `prefers-reduced-motion` setting

## ⚡ Performance

- **Hardware Acceleration**: Uses `transform: translateZ(0)` and `will-change`
- **Optimized Animations**: 60fps with `requestAnimationFrame`
- **Efficient Selectors**: Minimal DOM queries
- **Memory Management**: Proper cleanup and event handling

## 🎨 Browser Support

- **Chrome**: 88+ (full support)
- **Firefox**: 87+ (full support)
- **Safari**: 14+ (full support)
- **Edge**: 88+ (full support)

## 📦 Installation

### NPM (if published)

```bash
npm install cosmic-glassmorphism
```

### CDN

```html
<link
  rel="stylesheet"
  href="https://cdn.jsdelivr.net/npm/cosmic-glassmorphism@1.0.0/css/glassmorphism.css"
/>
<script src="https://cdn.jsdelivr.net/npm/cosmic-glassmorphism@1.0.0/js/cursor-light.js"></script>
```

### Manual Download

1. Download the package files
2. Include `css/glassmorphism.css` in your project
3. Include `js/cursor-light.js` for cursor tracking (optional)

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

MIT License - see LICENSE file for details

## 🙏 Acknowledgments

- Inspired by GitHub Copilot's design
- Apple's glassmorphism design language
- Modern CSS backdrop-filter capabilities
