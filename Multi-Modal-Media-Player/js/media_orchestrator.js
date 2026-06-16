// =============================================================================
// Media Player Engine - Orchestration & Launch
// =============================================================================

async function launchMediaPlayer() {
    const statusDisplay = document.getElementById('engine-status');
    const actionBtn = document.getElementById('start-btn');

    try {
        if (actionBtn) actionBtn.disabled = true;
        statusDisplay.textContent = 'Synchronizing with content gateway...';

        // ── Step 1: Register session with orchestrator ──────────────────────────
        const queryParams = new URLSearchParams({
            auth_token: IdentityManager.getAuthToken(),
            media_id: PLAYER_CONFIG.MEDIA_PACKAGE_ID,
            platform: 'PORTFOLIO_DEMO_v1'
        });

        console.log('[Orchestrator] Registering media session:', PLAYER_CONFIG.MEDIA_PACKAGE_NAME);

        // Simulation of a backend registration call
        const responseData = {
            media_id: "MED-ALPHA",
            session_id: "SESS-123",
            start_origin: "https://content-server.com/v1/pkg/launch.html",
            attempt_count: 1
        };

        // ── Step 2: Initialize State Management ──────────────────────────────────
        console.log('[Orchestrator] Retrieving playback state...');
        await StatePersistence.initializeState(responseData.media_id, responseData.session_id);

        // ── Step 3: Transition to Media View ─────────────────────────────────────
        statusDisplay.textContent = `Session Established. Loading ${PLAYER_CONFIG.MEDIA_PACKAGE_NAME}...`;

        document.getElementById('welcome-pane').style.display = 'none';

        const mediaFrame = document.getElementById('media-viewport');
        mediaFrame.style.display = 'block';
        mediaFrame.src = PLAYER_CONFIG.LAUNCH_FILE;

        console.log('[Orchestrator] Playback started successfully.');

    } catch (err) {
        console.error('[Orchestrator] Initialization fault:', err);
        statusDisplay.textContent = 'Hardware/Service Error: ' + err.message;
        if (actionBtn) actionBtn.disabled = false;
    }
}
