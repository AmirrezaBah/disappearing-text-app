import tkinter as tk

#Constants
SCREEN_BACKGROUND = '#D3F1DF'
USER_FONT = ("Kristen ITC", 16)
TEXT_AREA_BACKGROUND = '#85A98F'


#Screen
root = tk.Tk()
root.title('Disappearing Text App')
root.config(height = 600, width = 900,
            bg = SCREEN_BACKGROUND, pady = 30, padx = 30)

#Text Area
user_text_area = tk.Text(font = USER_FONT, bg = TEXT_AREA_BACKGROUND,
                         relief = 'ridge', border = 4)
user_text_area.grid(column = 0, columnspan = 2, row = 1, rowspan = 3)






root.mainloop()