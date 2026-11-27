from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

# 7-qubit quantum circuit for generating random ASCII values for the password.
# Constructed once to avoid unnecessary circuit initialization.
charCircuit = QuantumCircuit(7, 7)

for i in range(7):
    charCircuit.h(i)

for i in range(7):
    charCircuit.measure(i, i)

# 5-qubit quantum circuit for generating random lengths for the password.
# Constructed once to avoid unnescessary circuit initialization.
lengthCircuit = QuantumCircuit(5, 5)

for i in range(5):
    lengthCircuit.h(i)

for i in range(5):
    lengthCircuit.measure(i, i)

def use_circuit() -> int:
    """Simulates the 7-qubit quantum circuit to determine a decimal value for the ASCII conversion.

    Returns:
        A single 7-bit binary string.
    """
    
    simulator = AerSimulator()
    job = simulator.run(charCircuit, shots=1)
    return job.result().get_counts()

def use_loop_circuit() -> int:
    """Simulates the 5-qubit quantum circuit to determine a decimal value for the password length.

    Returns:
        A single 5-bit binary string.
    """

    simulator = AerSimulator()
    job = simulator.run(lengthCircuit, shots=1)
    return job.result().get_counts()
