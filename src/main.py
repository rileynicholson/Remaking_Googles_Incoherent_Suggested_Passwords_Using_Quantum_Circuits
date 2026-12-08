from quantum_circ import *

def run() -> None:
    """Runs the main program. Generates an accurate, incoherent Google suggested password."""
    totalValues = 0
    password = ""
    randomLoop = 0
    
    # Initializes the simulator for the quantum circuits.
    simulator = initialize_simulator()

    # Generates a random length for the password using a quantum circuit.
    lengthCircuit = initialize_circuit(2)
    
    while True:
        randomLoop = int(next(iter(use_circuit(lengthCircuit, simulator))), 2) + 12

        if (randomLoop >= 12 and randomLoop <= 15):
            break

    # Generates a bunch of randomized characters and combines them into one variable.
    charCircuit = initialize_circuit(7)
    
    while (totalValues < randomLoop):
        value = use_circuit(charCircuit, simulator)
        bitstring = next(iter(value))
        numeric = int(bitstring, 2)
        
        # Filters out restricted characters
        if (33 <= numeric <= 122
                and numeric not in range(38, 42)
                and numeric not in range(44, 46)
                and numeric not in range(59, 65)
                and numeric not in range(91, 95)
                and numeric != 34
                and numeric != 96):
            charac = chr(numeric)
            password += charac
            totalValues += 1
    
    print(password)


if __name__ == "__main__":
    """Confirms that the file is directly ran."""
    run()
