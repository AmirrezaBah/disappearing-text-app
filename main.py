from tkinter import messagebox
from tkinter import filedialog
import tkinter as tk
from functools import partial
import random

#Constants
SCREEN_BACKGROUND = '#D3F1DF'
FONT = ("Kristen ITC", 16)
TEXT_AREA_BACKGROUND = '#85A98F'
EASY_BUTTON_COLOR = '#3A7D44'
MEDIUM_BUTTON_COLOR = '#FFCF50'
HARD_BUTTON_COLOR = '#B82132'
INSANE_BUTTON_COLOR = '#99004C'
BUTTON_FONT = ("Kristen ITC", 16, 'bold')
SAVE_BUTTON_COLOR = '#5A6C57'
RESET_TIMER_BUTTON_COLOR = '#4D55CC'
INSTRUCTIONS_BUTTON_COLOR = '#497D74'
START_BUTTON_COLOR = '#1F7D53'
MOTIVATIONAL_BUTTON_COLOR = '#FF7043'

#Global Variables
difficulty = None
mins = None
seconds = 0
countdown_id = None

#Get Motivational Quotes
try:
    with open('motivational_quotes.txt', encoding = 'UTF-8') as file:
        quotes_list = [quote.strip('\n') for quote in file.readlines()]
except FileNotFoundError:
    quotes_list = None

#Screen
root = tk.Tk()
root.title('Disappearing Text App')
root.config(height = 400, width = 800,
            bg = SCREEN_BACKGROUND, pady = 10, padx = 10)

#Text Area
user_text_area = tk.Text(font = FONT, bg = TEXT_AREA_BACKGROUND,
                         relief = 'ridge', border = 4,
                         width = 50, height = 10, padx = 20,
                         pady = 20, wrap = 'word')
user_text_area.insert('end', 'You Will be Typing Here')
user_text_area.grid(column = 0, columnspan = 2, row = 1, rowspan = 5,
                    padx = 10, pady = 10)

#Timer Label
timer_label = tk.Label(root, text = 'Time Left:', font = FONT,
                       highlightthickness = 0, bg = SCREEN_BACKGROUND)
timer_label.grid(column = 1, row = 0 ,sticky = 'w')

#Timer Widget (Label OR Input(Readonly)?)
timer_widget = tk.Label(root, text = '00:00', bg = SCREEN_BACKGROUND,
                        font = FONT, highlightthickness = 0)
timer_widget.grid(column = 1, row = 0, sticky = 'w', padx = 120)

#Difficulty Label
difficulty_label = tk.Label(root, text = 'Difficulty:', bg = SCREEN_BACKGROUND,
                        font = FONT, highlightthickness = 0)
difficulty_label.grid(column = 2, row = 1, padx = 10, sticky = 'w')

#Set Time Function
def set_time(level):
    global difficulty, mins, seconds
    if level == 'E':
        difficulty = 'Easy'
        mins = 6
        seconds = 0
        timer_widget.config(text = f'{mins}:0{seconds}')
    elif level == 'M':
        difficulty = 'Medium'
        mins = 3
        seconds = 0
        timer_widget.config(text=f'{mins}:0{seconds}')
    elif level == 'H':
        difficulty = 'Hard'
        mins = 1
        seconds = 0
        timer_widget.config(text=f'{mins}:0{seconds}')
    else:
        difficulty = 'Insane'
        mins = 0
        seconds = 20
        timer_widget.config(text = f'{mins}:{seconds}')

#Difficulty Buttons
easy_button = tk.Button(root, text = 'Easy', font = BUTTON_FONT, relief = 'sunken',
                        border = 4, bg = EASY_BUTTON_COLOR,
                        width = 8, command = partial(set_time, 'E'))
easy_button.grid(column = 2, row = 2, padx = 10)

medium_button = tk.Button(root, text = 'Medium', font = BUTTON_FONT, relief = 'sunken',
                        border = 4, bg = MEDIUM_BUTTON_COLOR,
                        width = 8, command = partial(set_time, 'M'))
medium_button.grid(column = 2, row = 3, padx = 10)

hard_button = tk.Button(root, text = 'Hard', font = BUTTON_FONT, relief = 'sunken',
                        border = 4, bg = HARD_BUTTON_COLOR,
                        width = 8, command = partial(set_time, 'H'))
hard_button.grid(column = 2, row = 4, padx = 10)

insane_button = tk.Button(root, text = 'Insane', font = BUTTON_FONT, relief = 'sunken',
                        border = 4, bg = INSANE_BUTTON_COLOR,
                        width = 8, command = partial(set_time, 'I'))
insane_button.grid(column = 2, row = 5, padx = 10)

#Finish Round Function
def finish_round():
    global mins, seconds, difficulty
    easy_button.config(state = 'normal')
    medium_button.config(state = 'normal')
    hard_button.config(state = 'normal')
    insane_button.config(state = 'normal')
    instructions_button.config(state = 'normal')
    start_button.config(state = 'normal')
    difficulty = None
    mins = None
    timer_widget.config(text = '0:00')
    seconds = 0


#Save Text Function
def save_text():
    global countdown_id
    if countdown_id is not None:
        root.after_cancel(countdown_id)
        finish_round()
        countdown_id = None
    user_input = user_text_area.get("1.0", "end").strip()
    if not user_input:
        messagebox.showinfo(title='No Text Found',
                            message='No Text Was Written. '
                                    'You will be Redirected to the App.')
        user_text_area.insert('end', 'You Will be Typing Here')
        return
    file_save_path = filedialog.asksaveasfilename(defaultextension=".txt",
                                                  filetypes=[("Text Files", "*.txt"),
                                                             ("All Files", "*.*")])
    if file_save_path == '':
        delete_file = messagebox.askyesno(title = 'Unsaved Text',
                                          message = 'Save Unsuccessful. '
                                                    'Do You Wish to Proceed? ')
        if delete_file:
            user_text_area.delete('1.0', 'end')
            user_text_area.insert('end', 'You Will be Typing Here')
            messagebox.showinfo(title = 'Text Deleted',
                                message = 'Text Deleted Without Saving')
        else:
            messagebox.showinfo(title = 'Redirection',
                                message = 'You will be Redirected to the App.')
            return
    else:
        with open(file_save_path, mode = 'w') as new_file:
            text_to_write = user_text_area.get("1.0", "end")
        new_file.write(text_to_write)
        messagebox.showinfo(title = 'File Saved',
                            message = f'File Saved in:\n\n {file_save_path}')
        user_text_area.delete('1.0', 'end')
        user_text_area.insert('end', 'You Will be Typing Here')

#Save Button
save_button = tk.Button(root, text = 'Save', font = BUTTON_FONT, relief = 'sunken',
                        border = 4, bg = SAVE_BUTTON_COLOR,
                        width = 8, command = save_text)
save_button.grid(column = 0, row = 6, pady = 10)

#Reset Timer Function
# noinspection PyUnusedLocal
def reset_timer(event = None):
    global countdown_id
    root.after_cancel(countdown_id)
    countdown_id = None
    set_time(level = difficulty)
    time_countdown()

#Save Me Button (Reset Timer)
save_me_button = tk.Button(root, text = 'Reset Timer', font = BUTTON_FONT, relief = 'sunken',
                           border = 4, bg = RESET_TIMER_BUTTON_COLOR,
                           width = 12, command = reset_timer)
save_me_button.grid(column = 1, row = 6, pady = 10)

#Get Random Quote
def get_quote():
    if quotes_list is not None:
        random_quote = random.choice(quotes_list)
        messagebox.showinfo(title = 'Motivational Quote',
                            message = random_quote)
    else:
        messagebox.showinfo(title = 'File Not Found',
                            message = 'Motivational Quotes File Not Found. '
                                      'Function  Unavailable at the Time.')

#Motivational Quote Button
motivational_quote_button = tk.Button(root, text = 'Motivational\n'
                                                   'Quote', font = BUTTON_FONT,
                                      relief = 'sunken',
                           border = 4, bg = MOTIVATIONAL_BUTTON_COLOR,
                           width = 12, command = get_quote)
motivational_quote_button.grid(column = 1, row = 7, pady = 10)


#Instructions Command (Show Instructions)
def show_instructions():
    messagebox.showinfo(title = 'Instructions',
                        message = 'Welcome to the Disappearing Text Challenge!\n\n'
                                  'First, Please Choose a Difficulty Level.\n\n'
                                  'On Easy, the Timer will be Set to 6 Mins, '
                                  'On Medium to 3 Mins, On Hard to 1 Min and '
                                  'On Insane to only 20 Seconds.\n\n'
                                  'After the timer Hits Zero, '
                                  'You Will Get a Prompt to Save Your Work '
                                  'and Then, Your Entire Text Will be Deleted! '
                                  'Reset the Timer by Continuing to Type or Simply '
                                  'Pressing the Reset Timer Button!\n\n'
                                  'After Choosing a Difficulty and Pressing the Start Button, '
                                  'the Default Text Will be Deleted and '
                                  'the Insertion Cursor Will be Automatically Placed in the '
                                  'Text Area so that You Can Start Right Away!\n\n'
                                  'Good Luck!')

#Instructions button
instructions_button = tk.Button(root, text = 'Instructions', font = BUTTON_FONT, relief = 'sunken',
                                border = 4, bg = INSTRUCTIONS_BUTTON_COLOR,
                                width = 10, command = show_instructions)
instructions_button.grid(column = 0, row = 7, pady = 10)

#Disable Buttons Function
def disable_buttons():
    easy_button.config(state = 'disabled')
    medium_button.config(state = 'disabled')
    hard_button.config(state = 'disabled')
    insane_button.config(state = 'disabled')
    instructions_button.config(state='disabled')
    start_button.config(state = 'disabled')

#Time Countdown Function
def time_countdown():
    global mins, seconds, countdown_id
    if mins >= 0:
        if mins == 0 and seconds == 0:
            root.after_cancel(countdown_id)
            finish_round()
            save_text()
            return
        elif seconds > 0:
            seconds -= 1
            if seconds < 10:
                timer_widget.config(text = f'{mins}:0{seconds}')
            else:
                timer_widget.config(text = f'{mins}:{seconds}')
        elif seconds == 0:
            mins -= 1
            seconds = 59
            timer_widget.config(text = f'{mins}:{seconds}')
        countdown_id = root.after(ms = 1000, func = time_countdown)


#Start Timer Function
def start_timer():
    if difficulty is None:
        messagebox.showinfo(title = 'No Difficulty Chosen',
                            message = 'Please Choose a Difficulty First.')
    else:
        user_text_area.delete('1.0', 'end')
        user_text_area.focus_set()
        disable_buttons()
        time_countdown()


#Start Button
start_button = tk.Button(root, text = 'Start', font = BUTTON_FONT, relief = 'sunken',
                                border = 4, bg = START_BUTTON_COLOR,
                                width = 8, command = start_timer)
start_button.grid(column = 2, row = 7, pady = 10)

root.bind('<Key>', func = reset_timer)
root.mainloop()