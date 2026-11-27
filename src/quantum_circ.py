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

def use_circuit(qc: QuantumCircuit) -> int:
    """Simulates the 7-qubit quantum circuit to determine a decimal value for the ASCII conversion.

    Returns:
        A single 7-bit binary string.
    """
    
    simulator = AerSimulator()
    job = simulator.run(qc, shots=1)
    return job.result().get_counts()

def use_loop_circuit(qc: QuantumCircuit) -> int:
    """Simulates the 5-qubit quantum circuit to determine a decimal value for the password length.

    Returns:
        A single 5-bit binary string.
    """

    simulator = AerSimulator()
    job = simulator.run(qc, shots=1)
    return job.result().get_counts()
