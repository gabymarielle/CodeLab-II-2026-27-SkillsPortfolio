from tkinter import *
from PIL import Image, ImageTk
import random 
from tkinter import ttk
import pygame

num1 = 0
num2 = 0
totalQues = 10
currentDifficulty = 'easy'
timer = None

folder = "Assessment 1 - Skills Portfolio/Exercise 1 - Maths Quiz/" 

# opens an image and resizes it
def loadImage(name, size=(1100, 619)):
    return ImageTk.PhotoImage(Image.open(folder + name).resize(size))


# puts first frame on top
def displayMenu(start):
    start.tkraise()

# resets the score and questions and then starts the quiz
def startQuiz(difficulty):
    global numQues, score, currentDifficulty
    currentDifficulty = difficulty
    numQues = 0 
    score = 0
    quiz_title.config(text=f'{difficulty.capitalize()} Difficulty')
    show_score.config(text='Score: 0')
    nextQuestion()


# difficulties
def easy_diff():
    startQuiz('easy')   
def moderate_diff():
    startQuiz('moderate')
def advanced_diff():
    startQuiz('advanced')


# randomly chooses the operation for addition and subtraction
def decideOperation():
    operation = ['+', '-']
    symbol = random.choice(operation)
    return symbol

# builds the question by taking the random numbers and putting it together with the operation
def displayProblem(num1, num2):
    oper = decideOperation()
    question = f"{num1} {oper} {num2}"
    return question

# generates random numbers based on the difficulty
def randomInt(difficulty):
    if difficulty == 'easy':
        num1 = random.randint(0, 9)
        num2 = random.randint(0, 9)
        return num1, num2
    elif difficulty == 'moderate':  
        num1 = random.randint(10, 99)
        num2 = random.randint(10, 99)
        return num1, num2
    elif difficulty == 'advanced':
        num1 = random.randint(1000, 9999)
        num2 = random.randint(1000, 9999)
        return num1, num2

# makes a new question and saves the answer
def askQuestion(difficulty):
    global current_answer, attempts
    attempts = 2
    num1, num2 = randomInt(difficulty)
    question = displayProblem(num1, num2)

    current_answer = eval(question)

    return question

# checks the user's answers 
def isCorrect():
    global attempts, score
    user_input = answer_input.get().strip()
    answer_input.delete(0, END)

    try:
        user_num = int(user_input)
    except ValueError:
        feedback.config(text='Please enter a valid number.')
        return                        # invalid input doesn't use an attempt

    if user_num == current_answer:
        stopTimer()
        feedback.config(text="Correct!")
        if attempts == 2:
            score += 10
        else:
            score += 5
        show_score.config(text=f'Score: {score}')
        #if else for attempt -> if attempt = 2 -> score += 10 | else -> score += 5 
        root.after(1000, nextQuestion)   # next question
    else:
        attempts -= 1
        if attempts == 0:
            stopTimer()
            feedback.config(text=f'Out of attempts! Answer: {current_answer}')
            root.after(1500, nextQuestion)   # next question
        else:
            feedback.config(text=f'Incorrect. {attempts} attempt(s) left.')

# goes to the next question and ends the quiz once it reaches 10 questions
def nextQuestion():
    global numQues
    if numQues == totalQues:
        # quiz ends and if score is over 50 it shows the victory background 
        # if score is lower than 50 it shows the fail background
        if score >= 50:
            victory_score.config(text=f'Your Score: {score}')
            victory_grade.config(text=displayResults())
            displayMenu(victory_frame)
        else:
            fail_score.config(text=f'Your Score: {score}')
            fail_grade.config(text=displayResults())
            displayMenu(fail_frame)
        return
    numQues += 1
    feedback.config(text='')
    quiz_button.config(state='normal')
    quiz_question.config(text=askQuestion(currentDifficulty))
    # picks a random background after ever question is answered 
    bg, enemy = random.choice(diff_backgrounds[currentDifficulty])
    if str(bg) == str(quiz_bg.cget('image')):
        bg, enemy = random.choice(diff_backgrounds[currentDifficulty])
    quiz_bg.config(image=bg)
    progress['value'] = numQues

    # timer only runs when the background has an enemy
    if enemy:
        startTimer()
    else:
        quiz_timer.config(text='')
    displayMenu(quiz_frame)

# messages shown with the ending screen depending on what score you get     
def displayResults():
    global score
    if score >= 90:
        return 'Wow! You are really good!'
    elif score >= 80:
        return 'Sooo good!'
    elif score >= 70:
        return 'Good job!'
    elif score >= 60:
        return 'Pretty good.'
    elif score >= 50:
        return 'Nice try!'
    elif score >= 40:
        return 'Oof..'
    else:
        return 'Better luck next time..'

# once timer starts it starts at 15 seconds
def startTimer():
    global time_left
    time_left = 15
    tick()

# shows the timer counting down and moves on when timer is finished 
def tick():
    global time_left, timer
    quiz_timer.config(text=f'Time: {time_left}')
    if time_left == 0:
        quiz_button.config(state='disabled')
        feedback.config(text=f'Time is up! Answer: {current_answer}')
        timer = root.after(1500, nextQuestion)
    else:
        time_left -= 1
        timer = root.after(1000, tick)

# cancels the timer
def stopTimer():
    if timer:
        root.after_cancel(timer)


root = Tk()
root.title('Math Quiz')
root.config(bg='white')
root.geometry('1100x619')
root.resizable(0,0)

# music that runs throughout the entire quiz and loops
pygame.mixer.init()
pygame.mixer.music.load("Assessment 1 - Skills Portfolio\Exercise 1 - Maths Quiz\Music.ogg")
pygame.mixer.music.set_volume(0.5)
pygame.mixer.music.play(-1)

# image dictionary for the menus and ending screens
images = {
    "start": loadImage("Cookie Run Escape.png"),
    "menu": loadImage("DifficultyMenu.png"),
    "victory": loadImage("Victory.png"),
    "fail": loadImage("Fail.png")
}

# different backgrounds for every difficulty 
# false = no enemy, true = has an enemy
diff_backgrounds = {
    'easy': [(loadImage("3.png"), False), (loadImage("4.png"), True), (loadImage("5.png"), False), (loadImage("6.png"), True)],
    'moderate':  [(loadImage("7.png"), False), (loadImage("8.png"), True), (loadImage("9.png"), False), (loadImage("10.png"), True)],
    'advanced': [(loadImage("11.png"), False), (loadImage("12.png"), True), (loadImage("13.png"), False), (loadImage("14.png"), True)]
}
# a starting placeholder
bg = diff_backgrounds['easy'][0][0]


# Starting Frame
start = Frame(root)
background = Label(start, image=images["start"], bd=0)
background.place(x=0, y=0)
background.lower()
startb = Button(start, text="Start", font=('Comfortaa'), width=15, command=lambda: displayMenu(main_frame)).pack(pady=(380, 10))
howplay = Button(start, text="How to Play", font=('Comfortaa'), width=15, command=lambda: displayMenu(h2p)).pack(pady=10)
quit = Button(start, text="Quit", font=('Comfortaa'), width=15, command=root.destroy).pack(pady=10)


start.place(x=0, y=0, width=1100, height=619)

# How to Play Frame
h2p = Frame(root, bg='brown')
Label(h2p, text="You are escaping the evil bakery, answer 10 questions on any difficulty to escape!", font=('Comfortaa'), bg='brown', fg='white', wraplength=500).pack(pady=5)
Label(h2p, text="Whenever there is an enemy there is a timer to answer the question and you do not get a second chance if time runs out", font=('Comfortaa'), bg='brown', fg='white', wraplength=500).pack(pady=5)
Label(h2p, text="If there is no enemy, there is no timer and you get a second chance to answer", font=('Comfortaa'), bg='brown', fg='white', wraplength=500).pack(pady=5)
Label(h2p, text="Have fun!", font=('Comfortaa'), bg='brown', fg='white').pack(pady=5)
Button(h2p, text="Close", font=('Comfortaa'), command=h2p.lower).pack(pady=10)

h2p.place(relx=0.5, rely=0.5, anchor='center', width=600, height=350)

# Main Menu Frame 
main_frame = Frame(root)
menubg = Label(main_frame, image=images["menu"], bd=0)
menubg.place(x=0, y=0)
menubg.lower()
label1 = Label(main_frame, text="Welcome to Cookie Run Escape!", font=('Comfortaa'), bg=None).pack(pady=(100, 10))
diff = Label(main_frame, text="Choose your difficulty:", font=('Comfortaa'), bg=None).pack(pady=20)
easydiff = Button(main_frame, text="Easy", font=('Comfortaa'), width=15, command=easy_diff).pack(pady=10)
moddiff = Button(main_frame, text="Moderate", font=('Comfortaa'), width=15, command=moderate_diff).pack(pady=10)
advdiff = Button(main_frame, text="Advanced", font=('Comfortaa'), width=15, command=advanced_diff).pack(pady=10)
back = Button(main_frame, text="Back", font=('Comfortaa'), width=10, command=lambda: displayMenu(start)).pack(pady=10)



main_frame.place(x=0, y=0, width=1100, height=619)  


# Quiz Frame
quiz_frame = Frame(root, bg='pink')
quiz_bg = Label(quiz_frame, image=bg, bd=0)
quiz_bg.place(x=0, y=0)
quiz_bg.lower()

# top area includes the difficulty and a progress bar that moves after every question
quiz_title = Label(quiz_frame, text="", font=('Comfortaa'), bg='#ba9265')
quiz_title.place(x=550, y=20, anchor="center")
progress = ttk.Progressbar(quiz_frame, maximum=10, length=300)
progress.place(x=550, y=45, anchor="center")

# bottom area includes the question, answer box, submit button, score, feedback, and timer
quiz_question = Label(quiz_frame, text="", font=('Comfortaa', 25), bg='#ba9265')  
quiz_question.place(x=230, y=530, anchor="center")
answer_input = Entry(quiz_frame, font=('Comfortaa', 30))    
answer_input.place(x=560, y=530, anchor="center")
quiz_button = Button(quiz_frame, text="Submit", font=('Comfortaa', 17), width=10, command=isCorrect)
quiz_button.place(x=880, y=530, anchor="center")
show_score = Label(quiz_frame, text="Score: 0", font=('Comfortaa'), bg='#ba9265')
show_score.place(x=150, y=460, anchor="center")
feedback = Label(quiz_frame, text="", font=('Comfortaa', 15), bg='#ba9265')
feedback.place(x=550, y=480, anchor="center")
quiz_timer = Label(quiz_frame, font=('Comfortaa', 20, 'bold'), bg='#ba9265', fg='red')
quiz_timer.place(x=550, y=590, anchor="center")

quiz_back = Button(quiz_frame, text="Back", font=('Comfortaa'), width=10, command=lambda: displayMenu(main_frame))
quiz_back.place(x=950, y=20)

quiz_frame.place(x=0, y=0, width=1100, height=619)


# Victory Frame
victory_frame = Frame(root)
victory_bg = Label(victory_frame, image=images["victory"], bd=0)
victory_bg.place(x=0, y=0)
victory_bg.lower()
victory_score = Label(victory_frame, font=('Comfortaa', 15), bg='#ba9265')
victory_score.pack(pady=(510, 10))
victory_grade = Label(victory_frame, font=('Comfortaa', 15), bg='#ba9265')
victory_grade.pack()
victory_button = Button(victory_frame, text="Return", font=('Comfortaa'), command=lambda: displayMenu(main_frame))
victory_button.place(x=950, y=20)
victory_frame.place(x=0, y=0, width=1100, height=619)

# Fail Frame
fail_frame = Frame(root)
fail_bg = Label(fail_frame, image=images["fail"], bd=0)
fail_bg.place(x=0, y=0)
fail_bg.lower()
fail_score = Label(fail_frame, font=('Comfortaa', 15),bg='#ba9265')
fail_score.pack(pady=(510, 10))
fail_grade = Label(fail_frame, font=('Comfortaa', 15), bg='#ba9265')
fail_grade.pack()
fail_button = Button(fail_frame, text="Return", font=('Comfortaa'), command=lambda: displayMenu(main_frame))
fail_button.place(x=950, y=20)
fail_frame.place(x=0, y=0, width=1100, height=619)


# displays the start screen first
displayMenu(start)
root.mainloop()