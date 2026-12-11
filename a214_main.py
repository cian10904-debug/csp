#   a214_simple_window1.py
#   A program creates a window on your screen using Tkinter.
import tkinter as tk
import multifactorgui as mfa
import initialize_info as init

root=tk.Tk()

info_list=[]
info_list=init.init(root)

root.mainloop()
