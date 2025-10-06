# Simulates telecom errors and network events

import random
from utils import log_event

class TelecomSimulator:
    def __init__(self):
        self.network_status = "OK"

    def simulate_call(self):
        outcome = random.choice(["SUCCESS", "DROP", "UNKNOWN_X99"])
        log_event(f"Call outcome: {outcome}")
        return outcome

    def simulate_data(self):
        outcome = random.choice(["DATA_OK", "TIMEOUT", "CONGESTION","DB_CONN_ERR"])
        log_event(f"Data transfer outcome: {outcome}")
        return outcome

    def simulate_network_event(self):
        self.network_status = random.choice(["OK", "DEGRADED", "DOWN"])
        log_event(f"Network status changed to: {self.network_status}")
        return self.network_status

