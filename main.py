from tkinter import messagebox
from tkinter import filedialog
import tkinter as tk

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

#Difficulty Buttons
easy_button = tk.Button(root, text = 'Easy', font = BUTTON_FONT, relief = 'sunken',
                        border = 4, bg = EASY_BUTTON_COLOR,
                        width = 8)
easy_button.grid(column = 2, row = 2, padx = 10)

medium_button = tk.Button(root, text = 'Medium', font = BUTTON_FONT, relief = 'sunken',
                        border = 4, bg = MEDIUM_BUTTON_COLOR,
                        width = 8)
medium_button.grid(column = 2, row = 3, padx = 10)

hard_button = tk.Button(root, text = 'Hard', font = BUTTON_FONT, relief = 'sunken',
                        border = 4, bg = HARD_BUTTON_COLOR,
                        width = 8)
hard_button.grid(column = 2, row = 4, padx = 10)

insane_button = tk.Button(root, text = 'Insane', font = BUTTON_FONT, relief = 'sunken',
                        border = 4, bg = INSANE_BUTTON_COLOR,
                        width = 8)
insane_button.grid(column = 2, row = 5, padx = 10)

#Save Text Function
def save_text():
    file_save_path = filedialog.asksaveasfilename(defaultextension=".txt",
                                                  filetypes=[("Text Files", "*.txt"),
                                                             ("All Files", "*.*")])
    if file_save_path == '':
        delete_file = messagebox.askyesno(title = 'Unsaved Text',
                                          message = 'Save Unsuccessful. '
                                                    'Do You Wish to Proceed? ')
        if delete_file:
            user_text_area.delete('1.0', 'end')
            messagebox.showinfo(title = 'Text Deleted',
                                message = 'Text Deleted Without Saving')
        else:
            messagebox.showinfo(title = 'Redirection',
                                message = 'You will be Redirected to the App.')
            return
    else:
        with open(file_save_path, mode = 'w') as file:
            text_to_write = user_text_area.get("1.0", "end")
            user_input = text_to_write.strip()
            if not user_input:
                messagebox.showinfo(title = 'No Text Found',
                                    message = 'No Text Was Written. '
                                              'You will be Redirected to the App.')
                return
            else:
                file.write(text_to_write)
                messagebox.showinfo(title = 'File Saved',
                                    message = f'File Saved in:\n\n {file_save_path}')



#Save Button
save_button = tk.Button(root, text = 'Save', font = BUTTON_FONT, relief = 'sunken',
                        border = 4, bg = SAVE_BUTTON_COLOR,
                        width = 8, command = save_text)
save_button.grid(column = 0, row = 6, pady = 10)

#Save Me Button (Reset Timer)
save_me_button = tk.Button(root, text = 'Reset Timer', font = BUTTON_FONT, relief = 'sunken',
                           border = 4, bg = RESET_TIMER_BUTTON_COLOR,
                           width = 12)
save_me_button.grid(column = 1, row = 6, pady = 10)

#Instructions Command (Show Instructions)
def show_instructions():
    messagebox.showinfo(title = 'Instructions',
                        message = 'Welcome to the Disappearing Text Challenge!\n\n'
                                  'First, Please Choose a Difficulty Level.\n\n'
                                  'On Easy, the Timer will be Set to 5 Mins, '
                                  'On Medium to 3 Mins, On Hard to 1 Min and '
                                  'On Insane to only 20 Seconds.\n\n'
                                  'After the timer Hits Zero, '
                                  'You Will Get a Prompt to Save Your Work '
                                  'and Then, Your Entire Text Will be Deleted! '
                                  'Reset the Timer by Continuing to Type!\n\n'
                                  'Good Luck!')

#Instructions button
instructions_button = tk.Button(root, text = 'Instructions', font = BUTTON_FONT, relief = 'sunken',
                                border = 4, bg = INSTRUCTIONS_BUTTON_COLOR,
                                width = 10, command = show_instructions)
instructions_button.grid(column = 0, row = 7, pady = 10)





root.mainloop()