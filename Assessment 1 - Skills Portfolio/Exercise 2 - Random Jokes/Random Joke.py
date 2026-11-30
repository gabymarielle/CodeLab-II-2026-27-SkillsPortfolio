from tkinter import *
from PIL import Image, ImageTk
import os
import random
import pygame

txtfile = os.path.dirname(os.path.abspath(__file__))
folder = "Assessment 1 - Skills Portfolio/Exercise 2 - Random Jokes/"

# opens an image and resizes it
def loadImage(name, size=(750, 500)):
    return ImageTk.PhotoImage(Image.open(folder + name).resize(size))

# Open the randomJokes.txt file
with open(f"{txtfile}/randomJokes.txt", "r") as file:
    jokes = file.readlines() # Reads all of the lines of the txt file

setup_text = ""
punchline_text = ""

# Switches from the first screen to the joke screen
def start_jokes():
    start_screen.place_forget()
    joke_screen.place(x=0, y=0, width=750, height=500)
    next_joke()

# When the 'Next Joke' button is pressed it continues to generate more jokes from the file 
def next_joke():
    global setup_text, punchline_text
    tell_joke = random.choice(jokes) # Randomizes the jokes in the txt file
    setup, punchline_text = tell_joke.strip().split("?", 1) # Splits the jokes from the punchline from the question mark symbol
    setup_text = setup + "?"
    joke_label.config(text=setup_text)

# Calls the last function because the punchline is split from the joke 
def show_punchline():
    joke_label.config(text=setup_text + "\n\n" + punchline_text)


root = Tk()
root.title('Random Jokes')
root.geometry('750x500')
root.resizable(0,0)

# music that runs throughout and loops
pygame.mixer.init()
pygame.mixer.music.load("Assessment 1 - Skills Portfolio\Exercise 2 - Random Jokes\sound-baord-spongebob.mp3")
pygame.mixer.music.set_volume(0.5)
pygame.mixer.music.play(-1)

images = {
    "tell_joke": loadImage("2.png"),
    "joke": loadImage("1.png"),
}

    
# Main Screen
start_screen = Frame(root)
start_bg = Label(start_screen, image=images["tell_joke"])
start_bg.place(x=0, y=0)
display_joke = Button(start_screen, text='Tell me a joke', font=('Comfortaa'), width=20, command=start_jokes)
display_joke.place(x=400, y=60)

# Joke Screen
joke_screen = Frame(root)
joke = Label(joke_screen, image=images["joke"])
joke.place(x=0, y=0)
joke_label = Label(joke_screen, text='', font=('Comfortaa', 16), bg='#8B5A2B',  fg="white", wraplength=320, justify='center')
joke_label.place(x=330, y=75, width=340, height=190)

# Buttons for jokes and a quit button to exit the window
punchline_button = Button(joke_screen, text='Show Punchline', font=('Comfortaa'), width=20, command=show_punchline).place(x=385, y=320)
next_button = Button(joke_screen, text='Next Joke', font=('Comfortaa'), width=20, command=next_joke).place(x=385, y=380)
quit_button = Button(joke_screen, text='Quit', font=('Comfortaa'), width=20, command=root.destroy).place(x=385, y=445)

# Fixes the position of the whole frame on the window
start_screen.place(x=0, y=0, width=750, height=500)


root.mainloop()