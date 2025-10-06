# Test cases for the telecom simulator

from error_simulation import TelecomSimulator
from utils import handle_error

def run_tests():
    sim = TelecomSimulator()

    print("\n--- Call Simulation ---")
    call_result = sim.simulate_call()
    handle_error(call_result)

    print("\n--- Data Simulation ---")
    data_result = sim.simulate_data()
    handle_error(data_result)

    print("\n--- Network Event Simulation ---")
    network_result = sim.simulate_network_event()
    handle_error(network_result)

if __name__ == "__main__":
    run_tests()

