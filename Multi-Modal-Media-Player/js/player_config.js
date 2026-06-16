// =============================================================================
// Media Player Engine - Global Configuration
// =============================================================================

const PLAYER_CONFIG = {
    // API Endpoints
    API_GATEWAY_URL: "https://api.your-platform.com/v1",
    CONTENT_ROOT: "media/standard_package/",
    
    // Package Metadata
    MEDIA_PACKAGE_ID: "MED-99-ALPHA",
    MEDIA_PACKAGE_NAME: "Advanced Analytics Training",
    
    // Playback Settings
    AUTO_RESUME: true,
    DEBUG_MODE: false,
    
    // Resource Mappings
    LAUNCH_FILE: "index.html"
};

// Export configuration
if (typeof module !== 'undefined') {
    module.exports = PLAYER_CONFIG;
}
