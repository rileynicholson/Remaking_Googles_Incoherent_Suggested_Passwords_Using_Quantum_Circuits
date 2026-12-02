from quantum_circ import *

def run() -> None:
    """Runs the main program. Generates an accurate, incoherent Google suggested password."""
    totalValues = 0
    password = ""
    randomLoop = 0
    
    # Initializes the simulator for the quantum circuits.
    simulator = initialize_simulator()

    # Generates a random length for the password using a quantum circuit.
    lengthCircuit = initialize_circuit(5)
    
    while True:
        randomLoop = int(next(iter(use_circuit(lengthCircuit, simulator))), 2)

        if (randomLoop >= 12 and randomLoop <= 15):
            break

    # Generates a bunch of random characters and combines them into one variable.
    charCircuit = initialize_circuit(7)
    
    while (totalValues < randomLoop):
        value = use_circuit(charCircuit, simulator)
        bitstring = next(iter(value))
        numeric = int(bitstring, 2)

        if (numeric >= 48 and numeric <= 125):
            charac = chr(numeric)
            password += charac
            totalValues += 1

    print(password)
    

if __name__ == "__main__":
    """Confirms that the file is directly ran."""
    run()
