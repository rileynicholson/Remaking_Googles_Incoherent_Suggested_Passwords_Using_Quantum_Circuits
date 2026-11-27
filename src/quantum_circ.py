from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

def use_circuit() -> int:
    """Creates and simulates a 7-qubit quantum circuit to determine a decimal value for the ASCII conversion.

    Returns:
        A single 7-bit binary string.
    """
    qc = QuantumCircuit(7, 7)

    for i in range(7):
        qc.h(i)

    for i in range(7):
        qc.measure(i, i)

    simulator = AerSimulator()
    job = simulator.run(qc, shots=1)

    return job.result().get_counts()

def use_loop_circuit() -> int:
    """Creates and simulates a 5-qubit quantum circuit to determine a decimal value for the password length.

    Returns:
        A single 5-bit binary string.
    """
    qc = QuantumCircuit(5, 5)

    for i in range(5):
        qc.h(i)

    for i in range(5):
        qc.measure(i, i)

    simulator = AerSimulator()
    job = simulator.run(qc, shots=1)

    return job.result().get_counts()
