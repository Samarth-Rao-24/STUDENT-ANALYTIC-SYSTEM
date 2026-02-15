from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
import mysql.connector
from tkinter import messagebox
import tkinter as tk
import matplotlib.pyplot as plt


root=tk.Tk()
root.geometry("1530x790+0+0")
root.title("Main Window")
def dummy_login():
    logged_in_teachers={}

    def open_new_window1():
        try:
            root.destroy()
            exec(open("main_page1.py").read())
        except Exception as e:
            messagebox.error('Error', f'Error opening main_page1.py: {e}')

    def open_new_window2():
        try:
            root.destroy()
            exec(open("main_page2.py").read())
        except Exception as e:
            messagebox.showerror('Error', f'Error opening main_page2.py: {e}')

    def selection():
        root3=Toplevel()
        root3.geometry('500x280+0+0')
        root3.resizable(0,0)
        bgImage3=ImageTk.PhotoImage(file=r'selection.png')
        bgLabel3=Label(root3, image=bgImage3)
        bgLabel3.place(x=0,y=0)
        
        bt1=Button(root3, text='Class 11',font=('Open Sans', 20, 'bold'), bd=0, fg='white', bg='#363062',activeforeground='#823223', activebackground='#2e718c', cursor='hand2', width=17, command=open_new_window2)
        bt1.place(x=25, y=100)
        bt2=Button(root3, text='Class 12',font=('Open Sans', 20, 'bold'), bd=0, fg='white', bg='#363062',activeforeground='#823223', activebackground='#2e718c', cursor='hand2', width=17, command=open_new_window1)
        bt2.place(x=25, y=170)
        root3.mainloop()

    def login_user():
        teacher_id=Teacher_IDEntry.get()
        if teacher_id in logged_in_teachers:
            messagebox.showinfo('Already Logged In', 'Teacher with ID {} is already logged in.'.format(teacher_id))
            return
        
        if teacher_id=='' or passwdEntry.get()=='':
            messagebox.showerror('Error', 'All information is required')
        else:
            try:
                con=mysql.connector.connect(host='localhost', user='root', passwd='scs123')
                mycursor=con.cursor()
            except:
                messagebox.showerror('Error', 'Connection is not established. Try again!')
                return

            mycursor.execute('use teacher')
            query='SELECT Teacher_ID FROM teacherdata WHERE Teacher_ID = %s AND password = %s'
            mycursor.execute(query, (teacher_id, passwdEntry.get()))
            row1=mycursor.fetchone()

            if row1 is None:
                messagebox.showerror('Error', 'Invalid Teacher_ID or password')
            else:
                logged_in_teachers[teacher_id]=True
                messagebox.showinfo('Welcome', 'Login successful')
                selection()
                

    def user_enter(event):
        if Teacher_IDEntry.get()=='Teacher_ID':
            Teacher_IDEntry.delete(0,END)

    def pass_enter(event):
        if passwdEntry.get()=='Password':
            passwdEntry.delete(0,END)

    def hide():
        openeye.config(file='closeye.png')
        passwdEntry.config(show='*')
        eyeButton.config(command=show)

    def show():
        openeye.config(file='openeye.png')
        passwdEntry.config(show='')
        eyeButton.config(command=hide)


    root=Tk()
    root.geometry('990x660')
    root.resizable(0,0)
    root.title("Teacher Login")
    bgImage=ImageTk.PhotoImage(file='Teacher Id.png')
    bgLabel=Label(root,image=bgImage)
    bgLabel.place(x=0,y=0)

    Teacher_IDEntry=Entry(root,width=25,font=('Microsoft Yahei UI Light',16,'bold'),bd=0,fg='#ee9f6c',bg='#2e718c')
    Teacher_IDEntry.place(x=136, y=210)
    Teacher_IDEntry.insert(0,'Teacher_ID')
    Teacher_IDEntry.bind('<FocusIn>',user_enter)

    frame1=Frame(root,width=275,height=3,bg='#823223')
    frame1.place(x=130, y=241)

    passwdEntry=Entry(root,width=25,font=('Microsoft Yahei UI Light',13,'bold'),bd=0,fg='#ee9f6c', bg='#2e718c')
    passwdEntry.place(x=136, y=288)
    passwdEntry.insert(0,'Password')
    passwdEntry.bind('<FocusIn>',pass_enter)

    frame2=Frame(root,width=275,height=3,bg='#823223')
    frame2.place(x=130, y=321)

    openeye=PhotoImage(file='openeye.png')
    eyeButton=Button(root,image=openeye,bd=0,bg='white',activebackground='white',cursor='hand2',command=hide)
    eyeButton.place(x=377, y=280)


    loginButton=Button(root, text='Login', font=('Open Sans', 18, 'bold'), bd=0, fg='white', bg='#2F5D70',activeforeground='#823223', activebackground='#2e718c', cursor='hand2', width=17, command=login_user)
    loginButton.place(x=130, y=370)

    root.mainloop()

def teacher_login_page():
    root.destroy()
    dummy_login()
    
def open_login_page():
    root.destroy()
    try:
        import LOGINPAGE
    except FileNotFoundError:
        pass

background_image=Image.open(r"mainbg.jpg")
background_image=background_image.resize((1530, 790), Image.LANCZOS)
background_photo=ImageTk.PhotoImage(background_image)
background_label=tk.Label(root, image=background_photo)
background_label.place(x=0, y=0, relwidth=1, relheight=1)

i1=Image.open(r"teacher.png")
new_size=(300, 300)  
resized_image=i1.resize(new_size, Image.LANCZOS)
photo1=ImageTk.PhotoImage(resized_image)
i1_label=tk.Label(root, image=photo1)
i1_label.place(x=250, y=150)

i2=Image.open(r"student1.png")
new_size=(300, 300)  
resized_image1=i2.resize(new_size, Image.LANCZOS)
photo2=ImageTk.PhotoImage(resized_image1)
i2_label=tk.Label(root, image=photo2)
i2_label.place(x=800, y=150)

b1=tk.Button(root, text="Teachers", command=teacher_login_page, font=("arial", 11, "bold"), width=16, fg="Brown")
b1.place(x=320, y=500)
b2=tk.Button(root, text="Students", command=open_login_page, font=("arial", 11, "bold"), width=16, fg="Brown")
b2.place(x=880, y=500)
root.mainloop()
