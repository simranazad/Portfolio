// =============================================================================
// Media Player Engine - Identity & Session Management
// =============================================================================

const IdentityManager = (function () {
    let _sessionToken = null;
    let _activeUser = "Guest";

    return {
        /**
         * Initializes the session with an encrypted token.
         */
        initializeSession: function (token) {
            _sessionToken = token;
            console.log("[Identity] Session token activated.");
        },

        /**
         * Returns the current authentication token.
         */
        getAuthToken: function () {
            // Retrieve from storage or local state
            return _sessionToken || localStorage.getItem('player_auth_token') || 'demo-token';
        },

        /**
         * Returns the active user identifier.
         */
        getUserIdentity: function () {
            return _activeUser;
        },

        /**
         * Sets the current user context.
         */
        setUserContext: function (username) {
            _activeUser = username;
        }
    };
})();

// Export module
if (typeof module !== 'undefined') {
    module.exports = IdentityManager;
}
