from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

def initialize_circuit(n: int) -> QuantumCircuit:
    """Initializes the circuit.

    Creates only one quantum circuit for each circuit type to be used across
    all simulations rather than creating a new quantum circuit for every single
    simulation.
    
    Args:
        n: The number of qubits required for the circuit.
    
    Returns:
        The newly created circuit.
    """
    
    circuit = QuantumCircuit(n, n)
    
    for i in range(n):
        circuit.h(i)
        
    for i in range(n):
        circuit.measure(i, i)
        
    return circuit

def initialize_simulator() -> AerSimulator:
    """Creates the simulator for the quantum circuits.

    Creates one simulator to be used across all simulations rather than creating
    a simulator for every single simulation.

    Returns:
        The simulator for the quantum circuits.
    """
    
    simulator = AerSimulator()
    return simulator

def use_circuit(qc: QuantumCircuit, simulator: AerSimulator) -> dict[str, int]:
    """Simulates the given quantum circuit once to get a binary string.

    Args:
        qc: The quantum circuit the function will simulate.
        simulator: The simulator for the quantum circuit.

    Returns:
        A dictionary containing the binary string and the amount of times it was generated (which should be once).
    """
    
    #simulator = AerSimulator()
    job = simulator.run(qc, shots=1)
    return job.result().get_counts()
