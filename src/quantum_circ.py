from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

def initialize_circuit(n: int) -> QuantumCircuit:
    """Initializes and creates the circuit.
    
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

def use_circuit(qc: QuantumCircuit) -> dict[str, int]:
    """Simulates the given quantum circuit once to get a binary string.

    Args:
        qc: The quantum circuit the function will simulate.

    Returns:
        A dictionary containing the binary string and the amount of times it was generated (which should be once).
    """
    
    simulator = AerSimulator()
    job = simulator.run(qc, shots=1)
    return job.result().get_counts()
