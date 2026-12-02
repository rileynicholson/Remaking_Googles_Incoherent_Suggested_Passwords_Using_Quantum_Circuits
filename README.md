# Recreating Google's Incoherent Suggested Passwords Using Quantum Circuits
Recently, I have been interested in building and simulating quantum circuits using `qiskit`, a Python library for designing quantum circuits. I learned how to build circuits that simulate randomness, which led me to this project.

In this project, I use quantum circuits and utillize their randomness in output to recreate Google's suggested password generator. You may have personally ran into Google's suggested password generator when creating an account on a website in Google Chrome before.


**Image of Google's Suggested Password Generator:**

![image](assets/screenshot(1).webp)


The passwords are great since they are a bunch of random characters combined together, it is nearly impossible for a potential intruder to guess. On top of that, Chrome saves the password in the user's Google account, so the user won't have to remember it off the top of their head. However, as you can see in the image above, the generated passwords are completely incoherent. The attacker won't be able to understand your password, but neither would you! The passwords are just a bunch of random characters combined together with no meaning. This is what made me think, since I can create and simulate randomness with quantum circuits in Python through `qiskit`, what if I were to recreate the visually bizarre passwords that Google generates for its users?

The premise of my program is simple, when the program runs, it outputs a password to the user that is around 12 to 15 characters in length, that's it.


**Image of My Project Being Executed in Command Prompt:**

![image](assets/screenshot(2).png)


However, while the user sees something simple happening on the surface with the output, under the hood, there are a lot of interesting parts moving around.

# How the Program Works
I feel like this section should be included since this Python project is not like most, especially with the inclusion of `qiskit` quantum circuits. I feel like some explanation should be mandatory for people to understand how the program works.


**Program Flow (QC means Quantum Circuit):**

![image](assets/screenshot(5).png)

It seems like a lot, and there might be some terms used you are not familiar with, which is completely fine. My goal by the end of this section is to explain the functionality behind each step to the point where you understand what is going on in the code.

## Step 1: The Program Starts
Regular Python procedures happen during this stage. The Python file makes sure that it is being directly ran, variables that will become useful later in the program are declared, nothing confusing (yet).

## Step 2: Password Length (12 to 15 Characters) is Determined with 5-Qubit Quantum Circuit
This is where the program starts to metaphorically dip its toes into quantum computing concepts. A quantum circuit is created, the circuit is simulated once, a binary string comes out of it, the binary is converted into a regular number, and the regular number is used as the length of the password. That is a summary of what happens at this stage. In addition, the program also checks to make sure that the value is within the range of 12 to 15. If the value is not within the range of 12 to 15, then this step will repeat itself until a value falls within the range. The circuit will be re-executed, then re-evaluated. Now, let's dig deeper.

**Drawing of the 5-Qubit Quantum Circuit:**

![image](assets/screenshot(4).png)

This drawing may look strange or complicated to most of you, but I will break the image down as best I can to make every moving part in this circuit understandable. I will also reassure you that if you can understand what is going on at this particular stage of the program, then you will understand other quantum concepts that happen in the program moving forward.

**"What does this drawing represent?"**

-This is an accurate drawing of the 5-qubit quantum circuit that determines the length of the password that is displayed to the user.

**"What is the purpose of using this circuit in relation to the overall program?"**

-The purpose of using this circuit is to get a randomized length between 1 to 31 (with values ranging only from 12 to 15 being valid) for the password. The circuit outputs a series of random 0's and 1's, as a single 5-digit binary string (I.E. 01100), then that binary string is translated into a regular number (I.E. 01100 -> 12). Using a quantum circuit for this instance is no different from using `import random` in functionality.

**"What is a Qubit?"**

-In order to understand what a qubit is, I feel like it is important to understand, or at least review, what a classical bit is. A bit, or binary digit, is the foundational building block of modern computers. It represents one of two values, 0 or 1. The closest real world explanation to a bit is a light switch. A light switch is either turned on (1) or turned off (0). A qubit is just like a bit, it is the foundational building block of modern quantum computers. It can represent 0 or 1, but the major difference is unlike a classical bit, a qubit can represent both 0 and 1 simultaneously. Without getting too complicated, this represents the quantum mechanical concept of superposition. Don't worry about superposition for now, we will get to that concept later. For now, just know that qubits are the foundation for quantum computing.

**"What do the q_0..q_4, the 'H', the 'M', and the 'c: 5/' mean? What do they represent?"**

-On the left side, the values ranging from q_0 to q_4 represent each of the 5 qubits in this 5-qubit circuit. It is also important to understand that the "q_" values are completely different from the "c: 5/". I will explain what "c: 5/" represents later in this answer.

-The 'H' represents a Hadamard gate. In Quantum terms, a Hadamard gate puts a qubit into a state of equal superposition. In regular terms, a qubit is essentially put into a randomized 50/50 state of either 0 or 1. We do not know if the qubit is 0 or 1 for certain, unless we specifically measure the qubit, then we will find out what its state really is. Think of it like a coin flip. When a coin is in the air, we do not know if it will be heads or tails, but when it lands, we will find out whether it is heads or tails.

-The 'M' represents measurement. In Quantum terms, measurement collapses a qubit's superposition into a definite outcome. In regular terms, we find out what a qubit's state actually is, then we store the results.

-The 'c: 5/' represents the classical register that stores the measurement results. Once the qubits are measured, their individual results are transfered into the register. The results are then combined into one binary string, and then the binary string is returned to the program.

-If we put these concepts together, then when the circuit is executed, for each of the 5 digits in the 5-qubit circuit, either a 0 or 1 is generated, all smaller outcomes are combined into one 5-digit number, then that number is returned to the program.

## Step 3: A 7-Qubit Quantum Circuit Generates a Binary String, Which is Later Converted to a Regular Number
This step is really similar to the previous step in functionality, but completely different in purpose. A quantum circuit is created, the circuit is simulated once, a binary string comes out of it, the binary is converted into a regular number, and then the regular number will be used in the next step to generate an individual character in the password. The program also validates that the generated number is within the range of 48 to 125. If the value is not in the given range, then this step will repeat itself until a value is within the range. If you understood what happened last step, then you will completely understand this step. The only difference between this step and the previous step is that the quantum circuit in this step works with a couple more qubits, that's it. Now, let's dig deeper.

**Drawing of the 7-Qubit Quantum Circuit:**

![image](assets/screenshot(3).png)

If you looked at the quantum circuit in the previous section, you will notice that these circuits are pretty similar. The only difference with this circuit is the amount of qubits that are in the circuit. There were 5 qubits in the previous circuit, and there are 7 qubits in this circuit. Everything else is pretty identical. This section will assume that you already know about qubits, q_0..q_6, H, M, and c: 7/. If you are unfamiliar with any of these concepts, please review the previous section. 

**"What does this drawing represent?"**

-This is an accurate drawing of the 7-qubit quantum circuit that determines the value of an individual character that is displayed to the user. The quantum circuit generates a binary value that is then translated into an ASCII character. We will cover the ASCII character conversion in the next step, for now, in this step, we will focus on the quantum circuit that gives the program a value to work with, and then the binary conversion.

**"What is the purpose of using this circuit in relation to the overall program?"**

-The purpose of using this circuit is to get a randomized binary value between 1 to 127 (with values ranging only from 48 to 125 being valid), convert the binary value to a regular number, and then take the regular number and translate it into an ASCII character to put in the password. For example, let's say the quantum circuit generates the value of 1100100. The binary value will be translated into a regular number, which would be 100. Then, the program would take the value of 100 and convert it into a ASCII character, and the process will be covered in the next step.

## Step 4: The Regular Number is Converted to an ASCII Character
The program takes a break from the quantum circuits in this step. The regular number produced from the previous step is converted into an ASCII character using Python's built in `chr()` function.

**Picture of the ASCII Table:**

![image](assets/ascii_table.png)

If you are unfamiliar with ASCII, the table showing values 0 to 127 in ASCII are listed above.

**"What is the purpose of using ASCII in relation to the overall program?"**

-Google's suggested passwords use a variety of different types of characters. These characters can be anything from uppercase and lowercase letters to symbols like `}`, `[`, or `^`. I wanted to use ASCII specifically for this project because I knew ASCII covered many different kinds of characters, and that is exactly what I would need to utilize for something like Google's suggested passwords.

**"Give an example on how this step would function when the program is running."**

-Let's use the same example number that was used in the previous section. After the 7-qubit quantum circuit runs and the binary value is translated into a regular number, we get 100. Now, we need to translate this value into an ASCII character. The program would use the `char()` function to convert it into an ASCII character, and the character `d` should be returned.

## Step 5: The Character is Added on to the Password, Steps 3 Through 5 Repeat
The step is pretty self-documented. The character returned in the previous step is added on to the password that will be returned to the user. Now, for size of the password that the program determined in step 2, steps 3 through 5 will be looped as many times. For example, in other words, if the program decided to make the password 12 characters long, then steps 3 through 5 will repeat 12 times. If the length is 13 characters, then the steps will repeat 13, and so on, and so on.

## Step 6: Once the Previously Determined Character Limit is Reached, the Password is Displayed
The step is also pretty self-documented. Once the program has reached the maximum length of the password, the loop stops, and the password is displayed to the user. For example, if the program picked 12 characters as the password length, and the program just added a 12th character, then the password will be displayed to the user.

# How to Run the Program

## Prerequisites
- **Git:** Required to clone the repository onto your computer. Can be downloaded from https://git-scm.com/install/windows.
- **Python:** Required to run the project. I used Python 3 for this project.
- **Qiskit and Qiskit_Aer Libraries:** These libraries are used in the project and are required for the project to compile. You can run this command in your command prompt to download the libraries:
```bash
pip install qiskit qiskit-aer
```

## Instructions
1. **Navigate to your command prompt, then clone the repository onto your computer.**
```bash
git clone https://github.com/rileynicholson/Remaking_Googles_Incoherent_Suggested_Passwords_Using_Quantum_Circuits.git
```
2. **`cd` to the project.** 
```bash
cd Remaking_Googles_Incoherent_Suggested_Passwords_Using_Quantum_Circuits    
```
3. **`cd` to the `src` in the project.**
```bash
cd src
```
4. **Run the project in either an IDE or command prompt.**
```bash
python main.py
```
&emsp; If the command does not work, try
```bash
python3 main.py
```

# Future Improvements to This Project
- The project is completed for the most part. If you noticed the commit count, the vast majority of the commits have been toward this `README.md`.
    - If I make any changes, it will most likely be smaller tweaks to the source code and the `README.md`.