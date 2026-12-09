import json
import time
import os

# In a real app, this would be a more robust storage like a database or a cloud service.
# For this example, we'll use a simple JSON file.
ANALYTICS_FILE = 'app_analytics.json'

def initialize_analytics():
    """Initializes the analytics data file if it doesn't exist."""
    if not os.path.exists(ANALYTICS_FILE):
        data = {
            "events": [],
            "users": {},
            "session_start_time": None
        }
        with open(ANALYTICS_FILE, 'w') as f:
            json.dump(data, f, indent=4)

def track_event(event_name, properties=None):
    """Tracks a specific event with optional properties."""
    if properties is None:
        properties = {}

    event_data = {
        "timestamp": time.time(),
        "event": event_name,
        "properties": properties
    }

    with open(ANALYTICS_FILE, 'r+') as f:
        data = json.load(f)
        data["events"].append(event_data)
        f.seek(0)
        json.dump(data, f, indent=4)
        f.truncate()

def track_user_property(user_id, property_name, property_value):
    """Tracks a property for a specific user."""
    with open(ANALYTICS_FILE, 'r+') as f:
        data = json.load(f)
        if user_id not in data["users"]:
            data["users"].setdefault(user_id, {}) # Ensure user entry exists
        data["users"][user_id][property_name] = property_value
        f.seek(0)
        json.dump(data, f, indent=4)
        f.truncate()

def start_session():
    """Marks the start of a user session."""
    with open(ANALYTICS_FILE, 'r+') as f:
        data = json.load(f)
        data["session_start_time"] = time.time()
        f.seek(0)
        json.dump(data, f, indent=4)
        f.truncate()

def end_session():
    """Calculates and logs session duration if session started."""
    with open(ANALYTICS_FILE, 'r+') as f:
        data = json.load(f)
        if data.get("session_start_time"):
            session_duration = time.time() - data["session_start_time"]
            track_event("session_end", {"duration_seconds": round(session_duration, 2)})
            data["session_start_time"] = None # Reset session start time
            f.seek(0)
            json.dump(data, f, indent=4)
            f.truncate()
        else:
            print("No active session to end.")

# --- Example Usage ---
if __name__ == "__main__":
    initialize_analytics()
    print(f"Analytics data will be stored in {ANALYTICS_FILE}")

    # Simulate a user session
    start_session()
    print("Session started.")

    # Track some basic events
    track_event("app_open")
    print("Tracked 'app_open' event.")

    track_event("button_click", {"button_name": "login"})
    print("Tracked 'button_click' event for login.")

    # Track a user property
    track_user_property("user123", "plan", "free")
    print("Tracked user property: plan=free for user123.")

    # Simulate some time passing
    time.sleep(2)

    track_event("view_screen", {"screen_name": "dashboard"})
    print("Tracked 'view_screen' event for dashboard.")

    # End the session
    end_session()
    print("Session ended.")

    print("\n--- Current Analytics Data ---")
    with open(ANALYTICS_FILE, 'r') as f:
        print(f.read())
