import obspython as obs

# --- Globals to store state ---
previous_streaming_state = False
previous_recording_state = False
previous_paused_state = False

def script_description():
    """Provides a description of the script for the OBS UI."""
    return "Monitors and logs OBS recording and streaming state changes to the script log."

def script_load(settings):
    """Called when the script is loaded."""
    global previous_streaming_state, previous_recording_state, previous_paused_state
    
    print("OBS Status Monitor: Script loaded.")
    
    # Get and print initial state
    is_streaming = obs.obs_frontend_streaming_active()
    is_recording = obs.obs_frontend_recording_active()
    is_paused = obs.obs_frontend_recording_paused()
    
    print("Initial OBS State:")
    print(f"  Streaming: {is_streaming}")
    print(f"  Recording: {is_recording}")
    print(f"  Paused:    {is_paused}")

    # Store initial state
    previous_streaming_state = is_streaming
    previous_recording_state = is_recording
    previous_paused_state = is_paused

    # Poll for changes every 500ms
    obs.timer_add(check_and_print_state_changes, 500)

def script_unload():
    """Called when the script is unloaded."""
    obs.timer_remove(check_and_print_state_changes)
    print("OBS Status Monitor: Script unloaded and timer removed.")

def check_and_print_state_changes():
    """Checks the current OBS state and prints if it has changed."""
    global previous_streaming_state, previous_recording_state, previous_paused_state

    is_streaming = obs.obs_frontend_streaming_active()
    is_recording = obs.obs_frontend_recording_active()
    is_paused = obs.obs_frontend_recording_paused()

    # Check if any state has changed
    if (is_streaming != previous_streaming_state or
        is_recording != previous_recording_state or
        is_paused != previous_paused_state):
        
        print("\nOBS state changed:")
        print(f"  Streaming: {is_streaming} (was {previous_streaming_state})")
        print(f"  Recording: {is_recording} (was {previous_recording_state})")
        print(f"  Paused:    {is_paused} (was {previous_paused_state})")

        # Update stored state
        previous_streaming_state = is_streaming
        previous_recording_state = is_recording
        previous_paused_state = is_paused
