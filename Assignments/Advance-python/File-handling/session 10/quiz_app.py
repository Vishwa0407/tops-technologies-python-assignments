'''
1.
<p>Create a program named 'quiz_app.py' that opens a Tkinter window with your own quiz title, a size of 450x350 set with geometry(), a heading Label and a Label showing the first of your 5 questions about Indian geography. Store the questions as a list of dictionaries with keys 'question', 'options' (4 choices) and 'answer'. Hint: Use `import tkinter as tk` and finish with root.mainloop().</p>
2.
<p>Add 4 option Buttons to 'quiz_app.py', placed in a 2x2 grid using grid(), showing the choices of the current question, plus a result Label. Clicking a button sets the result Label to 'Correct!' or 'Wrong!' using config(text=...). Hint: Use command=lambda option=option: check(option) so every button remembers its own choice. Constraint: Do not mix pack() and grid() in the same window.</p>
3.
<p>Add a score Label and a 'Next' Button to 'quiz_app.py' so that Next loads the following question and its four choices, and each correct answer adds 1 to the score. Test by answering the 5 questions with 3 right and 2 wrong; the Label must show 3. Hint: Keep the question index and score in a dictionary such as state = {'index': 0, 'score': 0} so the button functions can change them.</p>
4.
<p>Finish 'quiz_app.py' so that after question 5 the option buttons are replaced by a Label showing 'Your score: x/5' and a Restart Button that resets the quiz. Play it twice, once with all correct answers and once with all wrong, ask one friend to play a round, and submit the file. Hint: config(state='disabled') switches a button off.</p>
'''