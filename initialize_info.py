import tkinter as tk

def init(self):

    self.frame_init = tk.Frame(self)
    self.title("Initialize info")
    self.frame_init.grid(row=0, column=0, sticky="news")

    self.lbl_username = tk.Label(self.frame_init,text="Username")
    self.lbl_username.pack(pady=5)
    self.ent_username = tk.Entry(self.frame_init, bd=3)
    self.ent_username.pack(pady=5)

    self.lbl_passwd = tk.Label(self.frame_init,text="Password")
    self.lbl_passwd.pack(pady=5)
    self.ent_password = tk.Entry(self.frame_init, bd=3)
    self.ent_password.pack(pady=5)

    self.lbl_secret_qstn=tk.Label(self.frame_init, text="Your secret question")
    self.lbl_secret_qstn.pack(pady=5)
    self.ent_secret_qstn=tk.Entry(self.frame_init)
    self.ent_secret_qstn.pack(pady=5)

    self.lbl_a=tk.Label(self.frame_init, text="Answer of your secret question")
    self.lbl_a.pack(pady=5)
    self.ent_a=tk.Entry(self.frame_init, bd=3)
    self.ent_a.pack(pady=5)

    self.btn_init = tk.Button(self.frame_init, text="DONE!", command=self.frame_init.destroy)
    self.btn_init.pack(padx=175, pady=20)

    # show this authenticate frame
    self.frame_init.tkraise()
    s_un = self.ent_username.get()
    s_pw = self.ent_password.get()
    s_sq=self.ent_secret_qstn.get()
    s_a=self.ent_a.get()    
    finish_init(self)
    return s_un, s_pw, s_sq, s_a

def finish_init(self):
    self.frame_finish=tk.Frame(self)
    self.title("Finished initialization")
    self.finish=tk.Label(self.frame_finish, text="Now you can close these windows.")
