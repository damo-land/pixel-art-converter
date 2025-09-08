/**
 * Apple-Style Cursor Tracking Light Source
 * Creates dynamic lighting that follows the mouse cursor
 */

class CursorLightTracker {
    constructor() {
        this.isEnabled = true;
        this.smoothing = 0.15; // Smooth following (0-1, lower = smoother)
        this.currentX = 50;
        this.currentY = 50;
        this.targetX = 50;
        this.targetY = 50;
        
        // Performance optimization
        this.rafId = null;
        this.lastUpdate = 0;
        this.updateInterval = 16; // ~60fps
        
        this.init();
    }
    
    init() {
        // Add mouse move listener with throttling
        document.addEventListener('mousemove', this.handleMouseMove.bind(this));
        
        // Add mouse leave listener to reset position
        document.addEventListener('mouseleave', this.handleMouseLeave.bind(this));
        
        // Start the animation loop
        this.animate();
        
        console.log('🌟 Cursor light tracking initialized');
    }
    
    handleMouseMove(event) {
        const now = Date.now();
        if (now - this.lastUpdate < this.updateInterval) return;
        
        // Convert mouse position to percentage
        this.targetX = (event.clientX / window.innerWidth) * 100;
        this.targetY = (event.clientY / window.innerHeight) * 100;
        
        this.lastUpdate = now;
    }
    
    handleMouseLeave() {
        // Smoothly return to center when mouse leaves
        this.targetX = 50;
        this.targetY = 50;
    }
    
    animate() {
        if (!this.isEnabled) return;
        
        // Smooth interpolation towards target
        this.currentX += (this.targetX - this.currentX) * this.smoothing;
        this.currentY += (this.targetY - this.currentY) * this.smoothing;
        
        // Update CSS custom properties for light source position
        this.updateLightPosition();
        
        // Continue animation
        this.rafId = requestAnimationFrame(() => this.animate());
    }
    
    updateLightPosition() {
        const root = document.documentElement;
        
        // Calculate light influence on different gradient layers
        const uploadCenterX = 50; // Upload area center
        const uploadCenterY = 50;
        const sidebarCenterX = 20; // Sidebar area center (left side)
        const sidebarCenterY = 50;
        
        // Calculate distance-based influence
        const uploadDistance = this.getDistance(this.currentX, this.currentY, uploadCenterX, uploadCenterY);
        const sidebarDistance = this.getDistance(this.currentX, this.currentY, sidebarCenterX, sidebarCenterY);
        
        // Upload area light influence
        const uploadInfluence = Math.max(0, 1 - (uploadDistance / 50));
        const uploadLightX = this.lerp(uploadCenterX, this.currentX, uploadInfluence * 0.3);
        const uploadLightY = this.lerp(uploadCenterY, this.currentY, uploadInfluence * 0.3);
        
        // Sidebar area light influence  
        const sidebarInfluence = Math.max(0, 1 - (sidebarDistance / 50));
        const sidebarLightX = this.lerp(sidebarCenterX, this.currentX, sidebarInfluence * 0.3);
        const sidebarLightY = this.lerp(sidebarCenterY, this.currentY, sidebarInfluence * 0.3);
        
        // Update CSS custom properties
        root.style.setProperty('--cursor-x', `${this.currentX}%`);
        root.style.setProperty('--cursor-y', `${this.currentY}%`);
        
        // Upload area light positions
        root.style.setProperty('--upload-light-x', `${uploadLightX}%`);
        root.style.setProperty('--upload-light-y', `${uploadLightY}%`);
        root.style.setProperty('--upload-light-intensity', uploadInfluence);
        
        // Sidebar light positions
        root.style.setProperty('--sidebar-light-x', `${sidebarLightX}%`);
        root.style.setProperty('--sidebar-light-y', `${sidebarLightY}%`);
        root.style.setProperty('--sidebar-light-intensity', sidebarInfluence);
        
        // Dynamic gradient intensities based on cursor proximity
        const uploadBlueIntensity = Math.max(0.3, uploadInfluence * 1.2);
        const uploadOrangeIntensity = Math.max(0.2, uploadInfluence * 0.8);
        const uploadGreenIntensity = Math.max(0.15, uploadInfluence * 0.9);
        
        root.style.setProperty('--dynamic-upload-blue-opacity', uploadBlueIntensity);
        root.style.setProperty('--dynamic-upload-orange-opacity', uploadOrangeIntensity);
        root.style.setProperty('--dynamic-upload-green-opacity', uploadGreenIntensity);
        
        // Sidebar dynamic intensities
        const sidebarPurpleIntensity = Math.max(0.2, sidebarInfluence * 0.7);
        const sidebarGreenIntensity = Math.max(0.15, sidebarInfluence * 0.6);
        const sidebarOrangeIntensity = Math.max(0.1, sidebarInfluence * 0.5);
        
        root.style.setProperty('--dynamic-sidebar-purple-opacity', sidebarPurpleIntensity);
        root.style.setProperty('--dynamic-sidebar-green-opacity', sidebarGreenIntensity);
        root.style.setProperty('--dynamic-sidebar-orange-opacity', sidebarOrangeIntensity);
        
        // Glass reflection effects based on cursor position
        this.updateGlassReflections();
    }
    
    updateGlassReflections() {
        const root = document.documentElement;
        
        // Calculate reflection angles and intensities for glass elements
        const glassElements = document.querySelectorAll('.upload-area, .sidebar, .glass-panel');
        
        glassElements.forEach(element => {
            const rect = element.getBoundingClientRect();
            const elementCenterX = (rect.left + rect.width / 2) / window.innerWidth * 100;
            const elementCenterY = (rect.top + rect.height / 2) / window.innerHeight * 100;
            
            // Calculate cursor position relative to element
            const relativeX = this.currentX - elementCenterX;
            const relativeY = this.currentY - elementCenterY;
            const distance = Math.sqrt(relativeX * relativeX + relativeY * relativeY);
            
            // Calculate reflection intensity (closer = stronger)
            const reflectionIntensity = Math.max(0, 1 - (distance / 40));
            
            // Calculate reflection angle (direction from cursor to element)
            const angle = Math.atan2(relativeY, relativeX) * (180 / Math.PI);
            
            // Calculate edge lighting positions
            const edgeX = Math.max(-1, Math.min(1, relativeX / 30));
            const edgeY = Math.max(-1, Math.min(1, relativeY / 30));
            
            // Update element-specific CSS custom properties
            const elementId = element.id || element.className.split(' ')[0];
            root.style.setProperty(`--${elementId}-reflection-intensity`, reflectionIntensity);
            root.style.setProperty(`--${elementId}-reflection-angle`, `${angle}deg`);
            root.style.setProperty(`--${elementId}-edge-x`, edgeX);
            root.style.setProperty(`--${elementId}-edge-y`, edgeY);
        });
    }
    
    getDistance(x1, y1, x2, y2) {
        return Math.sqrt(Math.pow(x2 - x1, 2) + Math.pow(y2 - y1, 2));
    }
    
    lerp(start, end, factor) {
        return start + (end - start) * factor;
    }
    
    // Control methods
    enable() {
        this.isEnabled = true;
        if (!this.rafId) this.animate();
    }
    
    disable() {
        this.isEnabled = false;
        if (this.rafId) {
            cancelAnimationFrame(this.rafId);
            this.rafId = null;
        }
        
        // Reset to defaults
        const root = document.documentElement;
        root.style.setProperty('--cursor-x', '50%');
        root.style.setProperty('--cursor-y', '50%');
    }
    
    setSmoothness(value) {
        this.smoothing = Math.max(0.01, Math.min(1, value));
    }
}

// Initialize cursor light tracking
let cursorLight;
document.addEventListener('DOMContentLoaded', () => {
    cursorLight = new CursorLightTracker();
    
    // Add toggle control (optional)
    document.addEventListener('keydown', (e) => {
        if (e.key === 'l' || e.key === 'L') {
            if (cursorLight.isEnabled) {
                cursorLight.disable();
                console.log('🌙 Cursor light disabled');
            } else {
                cursorLight.enable();
                console.log('🌟 Cursor light enabled');
            }
        }
    });
});

// Export for external use
window.CursorLightTracker = CursorLightTracker;
