# 🌌 Cosmic Glassmorphism Package

A reusable, advanced glassmorphism system with cursor-tracking light sources and multi-layer glass reflections.

## 📦 Package Structure

```
glassmorphism-package/
├── css/
│   └── glassmorphism.css          # Main CSS file with all glass effects
├── js/
│   └── cursor-light.js            # Cursor tracking JavaScript
├── docs/
│   └── README.md                  # Comprehensive documentation
├── examples/
│   └── index.html                 # Live examples and demos
├── package.json                   # NPM package configuration
└── README.md                      # This file
```

## 🚀 Quick Start

### 1. Include CSS

```html
<link rel="stylesheet" href="css/glassmorphism.css" />
```

### 2. Include JavaScript (Optional)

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
    <p class="glass-text">Your content</p>
  </div>
</div>
```

## 🎨 Features

- **🎯 Cursor-Tracking Light Sources** - Interactive lighting that follows mouse
- **🔮 Multi-Layer Glass Physics** - Three-layer reflection system with caustics
- **🌈 Dynamic Aura System** - Multiple gradient layers with random patterns
- **⚡ Performance Optimized** - Hardware acceleration and 60fps animations
- **📱 Responsive Design** - Scales for all screen sizes
- **♿ Accessibility** - Reduced motion support

## 🎛️ Configuration

| Attribute              | Values                                                          | Description            |
| ---------------------- | --------------------------------------------------------------- | ---------------------- |
| `data-aura`            | `cosmic-blue`, `cosmic-purple`, `cosmic-green`, `cosmic-orange` | Aura color theme       |
| `data-intensity`       | `0.3`, `0.5`, `0.7`, `0.8`, `1.0`                               | Aura intensity/opacity |
| `data-size`            | `small`, `medium`, `large`, `xlarge`                            | Aura size multiplier   |
| `data-cursor-tracking` | `true`, `false`                                                 | Enable cursor tracking |

## 📖 Documentation

See `docs/README.md` for comprehensive documentation including:

- Detailed usage examples
- CSS custom properties
- JavaScript API
- Browser support
- Performance tips

## 🎮 Live Examples

Open `examples/index.html` in your browser to see all effects in action.

## 📄 License

MIT License - Free to use in personal and commercial projects.

## 🤝 Contributing

Contributions welcome! Please read the documentation and test thoroughly.

---

**Made with ✨ for modern web interfaces**
