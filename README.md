# Recreating Google's Incoherent Suggested Passwords Using Quantum Circuits
Recently, I have been interested in building and simulating quantum circuits using `qiskit`, a Python library for designing quantum circuits. I learned how to build circuits that simulate randomness, which led me to this project.

In this project, I use quantum circuits and utillize their randomness in output to recreate Google's suggested password generator. You may have personally ran into Google's suggested password generator when creating an account on a website in Google Chrome before.


**Image of Google's Suggested Password Generator:**

![image](assets/screenshot(1).webp)


The passwords are great since they are a bunch of random characters combined together, it is nearly impossible for a potential intruder to guess. On top of that, Chrome saves the password in the user's Google account, so the user won't have to remember it off the top of their head. However, as you can see in the image above, the generated passwords are completely incoherent. The attacker won't be able to understand your password, but neither would you! The passwords are just a bunch of random characters combined together with no meaning. This is what made me think, since I can create and simulate randomness with quantum circuits in Python through `qiskit`, what if I were to recreate the visually bizarre passwords that Google generates for its users?

The premise of my program is simple, when the program runs, it outputs a password to the user that is around 12 to 15 characters in length, that's it.


**Image of My Project Being Ran in Command Prompt:**

![image](assets/screenshot(2).png)


However, while the user sees something simple happening on the surface with the output, under the hood, there are a lot of interesting parts moving around.

# How the Program Works
I feel like this section should be included since this Python project is not like most, especially with the inclusion of `qiskit` quantum circuits. I feel like some explanation should be mandatory for people to understand how the program works.


**Program Flow (QC means Quantum Circuit):**

![image](assets/screenshot(5).png)

It seems like a lot, and there might be some terms used you are not familiar with, which is completely fine. My goal by the end of this section is explaining the functionality behind each step to the point where you understand what is going on in the code.

## Step 1: The Program Starts
Regular Python procedures happen during this stage. The Python file makes sure that it is being directly ran, variables that will become useful later in the program are declared, nothing super confusing (yet).

## Step 2: Password Length (12 to 15 Characters) is Determined with 5-Qubit QC
This is where the program starts to metaphorically dip its toes into complexity. A auantum circuit is created, the circuit is simulated, a binary string comes out of it, the binary is converted into a regular number, and the regular number is used. That is a summary of what happens at this stage. In addition, the program also checks to make sure that the value is within the range of 12 to 15. Now, let's dig deeper.

**Drawing of the 5-Qubit Quantum Circuit:**

![image](assets/screenshot(4).png)

This drawing may look strange or complicated to most of you, but I will break the image down as best I can to make every moving part in this circuit understandable.


**"What does this drawing represent?"**

-This is an accurate drawing of the 5-qubit quantum circuit that determines the length of the password that is displayed to the user.


**"What is the purpose of using a circuit?"**

-The purpose of using this circuit is to get a randomized length for the password. Using a quantum circuit here is no different from using `import random` and the `random` library in functionality.


**What is a Qubit?**

-In order to understand what a qubit is, I feel like it is important to understand, or at the very least review, what a classical bit is. A bit, or binary digit, is the foundational building block of modern computers. It represents one of two values, 0 or 1. The closest real world explanation to a bit is a light switch. A light switch is either turned on (1) or turned off (0). A qubit is just like a bit, it is the foundational building block of modern quantum computers. It can represent 0 or 1, but the major difference is unlike a classical bit, a qubit can represent both 0 and 1 simultaneously. Without getting too complicated, this represents the quantum mechanical concept of superposition. Don't worry about superposition for now, we will get to that concept later. For now, just know that qubits are the foundation for quantum computing.

