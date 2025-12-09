import customtkinter as ctk
from tkinter import *
import time, sys
from GDI_effects.GDI import Effects

# Настройка внешнего вида
ctk.set_appearance_mode("system") # Доступные режимы: "dark", "light", "system"
ctk.set_default_color_theme("dark-blue") # Темы: "blue", "green", "dark-blue"

# Создание окна приложения
app = ctk.CTk()
app.title("SuperMini Terminal")
app.geometry("600x1000")

# Добавление виджетов
label3 = ctk.CTkLabel(app, text="Enter Command: ")
label3.pack(pady=10)

ent = ctk.CTkEntry(app, width=200)
ent.pack(pady=30)




def clickedfunc1():
    if ent.get() == "sys.app;_Data.down--Load_Content":
        efg = ctk.CTkEntry(app, width=155)
        efg.focus()
        efg.pack(pady=80)
        def clickedDara():
            if efg.get() == "Str.AppData: C:\Windows\py.exe":
                lbg = ctk.CTkLabel(app, text="Data Downloaded")
                time.sleep(4)
                lbg.pack(pady=50)

        btng = ctk.CTkButton(app, text="StartDownloading",command=clickedDara)
        btng.focus()
        btng.pack(pady=90)
    if ent.get() == "sysexit":
        sys.exit()
    if ent.get() == "all-() format-Java":
        time.sleep(3)
        labely = ctk.CTkLabel(app, text="Java downloaded.")
        labely.pack(pady=10)
    if ent.get() == "ConstFunc Confirm *(&&)":
        time.sleep(3)
        app.destroy()
        Effects.error_screen(1000)
        Effects.warning_screen(1000)
        Effects.glitch_screen()
    if ent.get() == "ConstForwardService":
        time.sleep(3)
        app.destroy()
        Effects.error_screen(1000)
        Effects.warning_screen(1000)
    if ent.get() == "ContentVersionService()":
        sys.exit()
    if ent.get() == "RotateScreen":
        Effects.rotate_screen()
    if ent.get() == "/Pomocodes##SetPrikol":
        Effects.error_screen(1000)
        Effects.warning_screen(1000)
        Effects.glitch_screen()
        Effects.type_text("/SETPROCOL")
        Effects.copy_screen()
        Effects.rainbow_blink()
        Effects.twisted_screen()
        Effects.rotate_screen()
    if ent.get() == "FileConstService":
        sys.exit()
    

        


btn = ctk.CTkButton(app, text="Enter", command=clickedfunc1)
btn.pack(pady=40)

    
    
    



# Запуск приложения
app.mainloop()