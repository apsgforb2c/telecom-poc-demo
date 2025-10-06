# Utility functions for logging and error handling

def log_event(message: str):
    print(f"[EVENT] {message}")

def handle_error(error_type: str):
    if error_type in ["DROP", "NO_SIGNAL", "TIMEOUT", "CONGESTION", "DOWN", "DEGRADED"]:
        print(f"[ERROR HANDLER] Handling error: {error_type}")
        return f"Handled {error_type}"
    return "No error"

