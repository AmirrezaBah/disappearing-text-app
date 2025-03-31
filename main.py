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


#Screen
root = tk.Tk()
root.title('Disappearing Text App')
root.config(height = 500, width = 900,
            bg = SCREEN_BACKGROUND, pady = 30, padx = 30)

#Text Area
user_text_area = tk.Text(font = FONT, bg = TEXT_AREA_BACKGROUND,
                         relief = 'ridge', border = 4)
user_text_area.grid(column = 0, columnspan = 2, row = 1, rowspan = 4)

#Timer Label
timer_label = tk.Label(root, text = 'Time Left:', font = FONT,
                       highlightthickness = 0, bg = SCREEN_BACKGROUND)
timer_label.grid(column = 1, row = 0 ,sticky = 'w')

#Timer Widget (Label OR Input(Readonly)?)
timer_widget = tk.Label(root, text = '00:00', bg = SCREEN_BACKGROUND,
                        font = FONT, highlightthickness = 0)
timer_widget.grid(column = 1, row = 0, sticky = 'w', padx = 120)

#Difficulty Buttons
easy_button = tk.Button(root, text = 'Easy',font = BUTTON_FONT, relief = 'sunken',
                        border = 4, bg = EASY_BUTTON_COLOR,
                        width = 8)
easy_button.grid(column = 2, row = 1, padx = 20)

medium_button = tk.Button(root, text = 'Medium',font = BUTTON_FONT, relief = 'sunken',
                        border = 4, bg = MEDIUM_BUTTON_COLOR,
                        width = 8)
medium_button.grid(column = 2, row = 2, padx = 20)

hard_button = tk.Button(root, text = 'Hard',font = BUTTON_FONT, relief = 'sunken',
                        border = 4, bg = HARD_BUTTON_COLOR,
                        width = 8)
hard_button.grid(column = 2, row = 3, padx = 20)

insane_button = tk.Button(root, text = 'Insane',font = BUTTON_FONT, relief = 'sunken',
                        border = 4, bg = INSANE_BUTTON_COLOR,
                        width = 8)
insane_button.grid(column = 2, row = 4, padx = 20)





root.mainloop()