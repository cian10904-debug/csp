#   a214_simple_window1.py
#   A program creates a window on your screen using Tkinter.
import tkinter as tk
import multifactorgui as mfa
import initialize_info as init

root=tk.Tk()
info=init.init(root)
mfa.MultiFactorAuth(root).set_authentication(info[0],info[1])
mfa.MultiFactorAuth(root).set_multiFactorAuthentication(info[2],info[3])


root.mainloop()