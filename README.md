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