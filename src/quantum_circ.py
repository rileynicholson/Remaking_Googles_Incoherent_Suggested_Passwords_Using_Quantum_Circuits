from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

def initialize_charCircuit() -> QuantumCircuit:
    """Initializes the 7-qubit character-generation circuit.
    
    Returns:
        The 7-qubit character-generation circuit.
    """
    
    charCircuit = QuantumCircuit(7, 7)
    
    for i in range(7):
        charCircuit.h(i)
        
    for i in range(7):
        charCircuit.measure(i, i)
        
    return charCircuit

def initialize_lengthCircuit() -> QuantumCircuit:
    """Initializes the 5-qubit password length-generation circuit.
    
    Returns:
        The 5-qubit password length-generation circuit.
    """
    
    lengthCircuit = QuantumCircuit(5, 5)
    
    for i in range(5):
        lengthCircuit.h(i)
        
    for i in range(5):
        lengthCircuit.measure(i, i)
        
    return lengthCircuit

def use_circuit(qc: QuantumCircuit) -> dict[str, str]:
    """Simulates the given quantum circuit once to get a binary string.

    Args:
        qc: The quantum circuit the function will simulate.

    Returns:
        A single binary string.
    """
    
    simulator = AerSimulator()
    job = simulator.run(qc, shots=1)
    return job.result().get_counts()
