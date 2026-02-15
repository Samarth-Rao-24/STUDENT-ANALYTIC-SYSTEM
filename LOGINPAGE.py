from tkinter import *
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector
from tkinter import ttk


#FUNCTIONS!!

def loginclass12():
        def login_user():
                username=usernameEntry.get()
                password=passwdEntry.get()

                if username=='' or password=='':
                    messagebox.showerror('Error', 'All Information are required')
                else:
                    try:
                        con=mysql.connector.connect(host='localhost', user='root', passwd='scs123',)
                        mycursor=con.cursor()
                        mycursor.execute('USE userdata')
                        mycursor.execute('SELECT username FROM data WHERE username=%s AND password=%s', (username, password))
                        row = mycursor.fetchone()

                        if row is None:
                            messagebox.showerror('Error', 'Invalid username or password')
                        else:
                            messagebox.showinfo('Welcome', 'Login successful')
                            con.close()
                            show_user_data(username)

                    except Exception as e:
                        messagebox.showerror('Error', f'Error: {e}')
                    finally:
                        con.close()

        def forget_pass():
                def change_passwd():
                        if user_entry.get()=='' or newpass_entry.get()=='' or connewpass_entry.get()=='':
                                messagebox.showerror('Error',"All Field are Required",parent=window)

                        elif newpass_entry.get()!= connewpass_entry.get():
                                messagebox.showerror("Error","Password and Confirm Password are not matching!",parent=window)
                        else:
                                con=mysql.connector.connect(host='localhost',user='root',passwd='scs123',database='userdata')
                                mycursor=con.cursor()
                                query="Select * from data where username=%s"
                                mycursor.execute(query, (user_entry.get(),))
                                row=mycursor.fetchone()
                                if row==None:
                                        messagebox.showerror('Error',"Incorrect Username",parent=window)
                                else:
                                        mycursor.execute("Update data set password=%s where username=%s",(newpass_entry.get(),user_entry.get()))
                                        con.commit()
                                        con.close()
                                        messagebox.showinfo("Success", "Password is Reset,please Login with your new password",parent=window)
                                        window.destroy()
                                        
                                        
                                
                                
                window=Toplevel()
                window.geometry('340x450')
                window.resizable(0,0)
                window.title("Change password")
                bgPic=ImageTk.PhotoImage(file=r'Forgot BG.png')
                bgLabel=Label(window,image=bgPic)
                bgLabel.grid()

                heading_label=Label(window, text="RESET PASSWORD",font=('arial','18','bold'),fg='Purple',bg='white')
                heading_label.place(x=50,y=10)

                userLabel=Label(window, text="Username",font=('arial',14,'bold'),fg='Black',bg='white')
                userLabel.place(x=40,y=80)

                user_entry=Entry(window,width=25,fg="#36454F", font=('arial', 11, 'bold' ), bd=0)
                user_entry.place(x=40,y=110)

                Frame(window,width=250, height=2 , bg='Black').place(x=40,y=130)

                passwdLabel=Label(window, text="New Password", font=('arial',14,'bold'), bg='white',fg='Black')
                passwdLabel.place(x=40,y=170)

                newpass_entry=Entry(window,width=25,fg="#36454F",font=('arial',11,'bold'),bd=0)
                newpass_entry.place(x=40,y=200)

                Frame(window,width=250, height=2 , bg='Black').place(x=40,y=220)

                conpasswdLabel=Label(window, text="Confirm New Password", font=('arial',14,'bold'), bg='white',fg='Black')
                conpasswdLabel.place(x=40,y=260)

                connewpass_entry=Entry(window,width=25,fg="#36454F",font=('arial',11,'bold'),bd=0)
                connewpass_entry.place(x=40,y=290)

                Frame(window,width=250, height=2 , bg='Black').place(x=40,y=310)

                submitbutton=Button(window,text="SUBMIT",bd=0,bg='white',fg='Purple',font=("Open Sans",'18','bold'),width=19,cursor='hand2',activebackground='white',activeforeground='Purple',command=change_passwd)
                submitbutton.place(x=10,y=360)

                window.mainloop()

                
        def signup_page():
            root.destroy()
            try:
                    import SIGNUP
            except ModuleNotFoundError:
                    pass
                
        def user_enter(event):
            if usernameEntry.get()=='Username':
                usernameEntry.delete(0,END)


        def pass_enter(event):
            if passwdEntry.get()=='Password':
                passwdEntry.delete(0,END)

        def hide():
            openeye.config(file=r'closeye.png')
            passwdEntry.config(show='*')
            eyeButton.config(command=show)

        def show():
            openeye.config(file=r'openeye.png')
            passwdEntry.config(show='')
            eyeButton.config(command=hide)

        def show_user_data(username):
            root2 = Toplevel()
            root2.geometry("790x790+0+0")
            root2.configure(bg='#0A2647')
            root2.resizable(0,0)
            

            lbl_title=Label(root2, text="SOUNDARYA CENTRAL SCHOOL", font=("times new roman", 30, "bold"), fg="#2C74B3", bg="#0A2647")
            lbl_title.pack(fill="x")

            bgImage2=ImageTk.PhotoImage(file=r'Stu-Report-12.png')
            bgLabel2=Label(root2, image=bgImage2)
            bgLabel2.place(x=0,y=0)

                

            try:
                con = mysql.connector.connect(host='localhost', user='root', passwd='scs123')
                mycursor = con.cursor()
                mycursor.execute('USE students')
                mycursor.execute('SELECT * FROM studentdata WHERE Student_name=%s', (username,))
                user_data = mycursor.fetchone()
            except Exception as e:
                messagebox.showerror('Error', f'Error: {e}')
            finally:
                con.close()

            if user_data:
                    personal_info_tree=ttk.Treeview(root2, columns=("Property", "Value"), show="headings", height=8)
                    personal_info_tree.heading("Property", text="Parameter", anchor="w")
                    personal_info_tree.heading("Value", text="Details", anchor="w")
                    personal_info_tree.place(x=80,y=180)

                    personal_info_tree.column("Property", width=300)  
                    personal_info_tree.column("Value", width=300) 

            labels_info = [f'Student name: {user_data[0]}',
                f'Roll no: {user_data[1]}',
                f'Class: {user_data[2]}',
                f'Email : {user_data[3]}',
                f'Phone no : {user_data[4]}',
                f'Address : {user_data[5]}',
                f'Weight : {user_data[6]}',
                f'Height : {user_data[7]}']

            for label_text in labels_info:
                property_name, property_value = label_text.split(":")
                personal_info_tree.insert("", "end", values=(property_name, property_value))

            # Marks Table
            marks_tree=ttk.Treeview(root2, columns=("Subject", "Marks"), show="headings", height=7)
            marks_tree.heading("Subject", text="Subject", anchor="w")
            marks_tree.heading("Marks", text="Marks", anchor="w")
            marks_tree.place(x=80,y=400)

            
            marks_tree.column("Subject", width=300)  
            marks_tree.column("Marks", width=300) 

            labels_marks = [
                ('English', user_data[8]),
                ('Physics', user_data[9]),
                ('Chemistry', user_data[10]),
                ('Maths', user_data[11]),
                ('Psychology', user_data[12]),
                ('Biology', user_data[13]),
                ('Computer', user_data[14]),
            ]

            for subject, marks in labels_marks:
                if marks is not None and marks != "":
                    marks_tree.insert("", "end", values=(subject, marks))

            # Remarks Table
            remarks_tree=ttk.Treeview(root2, columns=("Category", "Value"), show="headings", height=3)
            remarks_tree.heading("Category", text="Activities", anchor="w")
            remarks_tree.heading("Value", text="Grade", anchor="w")
            remarks_tree.place(x=80,y=600)

            remarks_tree.column("Category", width=300)
            remarks_tree.column("Value", width=300)

            remarks_tree.insert("", "end", values=("Student Remarks", user_data[15]))
            remarks_tree.insert("", "end", values=("Discipline", user_data[16]))
            remarks_tree.insert("", "end", values=("Attendance", user_data[17]))


            personal_info_tree.tag_configure('oddrow', background='#89CFF3', foreground='black')
            personal_info_tree.tag_configure('evenrow', background='#CDF5FD', foreground='black')

            marks_tree.tag_configure('oddrow', background='#89CFF3', foreground='black')
            marks_tree.tag_configure('evenrow', background='#CDF5FD', foreground='black')

            remarks_tree.tag_configure('oddrow', background='#89CFF3', foreground='black')
            remarks_tree.tag_configure('evenrow', background='#CDF5FD', foreground='black')


            for i, item in enumerate(personal_info_tree.get_children()):
                if i % 2==0:
                    personal_info_tree.item(item, tags=('evenrow',))
                else:
                    personal_info_tree.item(item, tags=('oddrow',))

            for i, item in enumerate(marks_tree.get_children()):
                if i % 2==0:
                    marks_tree.item(item, tags=('evenrow',))
                else:
                    marks_tree.item(item, tags=('oddrow',))

            for i, item in enumerate(remarks_tree.get_children()):
                if i % 2==0:
                        remarks_tree.item(item, tags=('evenrow',))
                else:
                        remarks_tree.item(item, tags=('oddrow',))

            
            root2.mainloop()
        

        #GUI!!
        root=Toplevel()
        root.geometry('990x660')
        root.resizable(0,0)
        root.title("LOGIN PAGE")
        bgImage=ImageTk.PhotoImage(file=r'PARENT LOGIN BG.png')
        bgLabel=Label(root, image=bgImage)
        bgLabel.place(x=0,y=0)

        heading=Label(root,text='USER LOGIN',font=('Microsoft Yahei UI Light',27,'bold'),bg='white',fg='darkgoldenrod1')
        heading.place(x=595,y=120)

        usernameEntry=Entry(root,width=25,font=('Microsoft Yahei UI Light',13,'bold'),bd=0,fg='MediumPurple2')
        usernameEntry.place(x=579,y=210)
        usernameEntry.insert(0,'Username')
        usernameEntry.bind('<FocusIn>',user_enter)

        frame1=Frame(root,width=275,height=3,bg='purple3')
        frame1.place(x=580,y=232)

        passwdEntry=Entry(root,width=25,font=('Microsoft Yahei UI Light',13,'bold'),bd=0,fg='MediumPurple2')
        passwdEntry.place(x=579,y=280)
        passwdEntry.insert(0,'Password')
        passwdEntry.bind('<FocusIn>',pass_enter)

        frame2=Frame(root,width=275,height=3,bg='purple3')
        frame2.place(x=580,y=302)

        openeye=PhotoImage(file=r'openeye.png')
        eyeButton=Button(root,image=openeye,bd=0,bg='white',activebackground='white',cursor='hand2',command=hide)
        eyeButton.place(x=820,y=270)

        forgetButton=Button(root,text='Forgot Password?',bd=0,bg='white',activebackground='white',cursor='hand2',font=('Microsoft Yahei UI Light',10,'bold'),fg='MediumPurple2',activeforeground='MediumPurple2',command=forget_pass)
        forgetButton.place(x=735,y=315)

        loginButton=Button(root,text='Login',font=('Open Sans',18,'bold'),bd=0,fg='white',bg='Purple',activeforeground='white',activebackground='MediumPurple3',cursor='hand2',width=17,command=login_user)
        loginButton.place(x=580,y=370)

        orLabel=Label(root,text='--------------- OR ---------------',font=('Open Sans',16),fg='MediumPurple2',bg='white')
        orLabel.place(x=580,y=450)

        signupLabel=Label(root,text="Don't have an account?",font=('Open Sans',14,'bold'),fg='MediumPurple2',bg='white')
        signupLabel.place(x=600,y=500)


        newaccountButton=Button(root,text='Create New Account',font=('Open Sans',12,'bold underline'),bd=0,fg='white',bg='Purple',activeforeground='white',activebackground='MediumPurple3',cursor='hand2',command=signup_page)
        newaccountButton.place(x=630,y=530)
        root.mainloop()

def loginclass11():
        def login_user():
                username=usernameEntry.get()
                password=passwdEntry.get()

                if username=='' or password=='':
                    messagebox.showerror('Error', 'All Information are required')
                else:
                    try:
                        con=mysql.connector.connect(host='localhost', user='root', passwd='scs123',)
                        mycursor=con.cursor()
                        mycursor.execute('USE userdata')
                        mycursor.execute('SELECT username FROM data WHERE username=%s AND password=%s', (username, password))
                        row = mycursor.fetchone()

                        if row is None:
                            messagebox.showerror('Error', 'Invalid username or password')
                        else:
                            messagebox.showinfo('Welcome', 'Login successful')
                            con.close()
                            show_user_data(username)

                    except Exception as e:
                        messagebox.showerror('Error', f'Error: {e}')
                    finally:
                        con.close()

        def forget_pass():
                def change_passwd():
                        if user_entry.get()=='' or newpass_entry.get()=='' or connewpass_entry.get()=='':
                                messagebox.showerror('Error',"All Field are Required",parent=window)

                        elif newpass_entry.get()!= connewpass_entry.get():
                                messagebox.showerror("Error","Password and Confirm Password are not matching!",parent=window_1)
                        else:
                                con=mysql.connector.connect(host='localhost',user='root',passwd='scs123',database='userdata')
                                mycursor=con.cursor()
                                query="Select * from data where username=%s"
                                mycursor.execute(query, (user_entry.get(),))
                                row=mycursor.fetchone()
                                if row==None:
                                        messagebox.showerror('Error',"Incorrect Username",parent=window_1)
                                else:
                                        mycursor.execute("Update data set password=%s where username=%s",(newpass_entry.get(),user_entry.get()))
                                        con.commit()
                                        con.close()
                                        messagebox.showinfo("Success", "Password is Reset,please Login with your new password",parent=window_1)
                                        window_1.destroy()
                                        
                                        
                                
                                
                window_1=Toplevel()
                window_1.geometry('340x450')
                window_1.resizable(0,0)
                window_1.title("Change password")
                bgPic=ImageTk.PhotoImage(file=r'Forgot BG.png')
                bgLabel=Label(window_1,image=bgPic)
                bgLabel.grid()

                heading_label=Label(window_1, text="RESET PASSWORD",font=('arial','18','bold'),fg='Purple',bg='white')
                heading_label.place(x=50,y=10)

                userLabel=Label(window_1, text="Username",font=('arial',14,'bold'),fg='Black',bg='white')
                userLabel.place(x=40,y=80)

                user_entry=Entry(window_1,width=25,fg="#36454F", font=('arial', 11, 'bold' ), bd=0)
                user_entry.place(x=40,y=110)

                Frame(window_1,width=250, height=2 , bg='Black').place(x=40,y=130)

                passwdLabel=Label(window_1, text="New Password", font=('arial',14,'bold'), bg='white',fg='Black')
                passwdLabel.place(x=40,y=170)

                newpass_entry=Entry(window_1,width=25,fg="#36454F",font=('arial',11,'bold'),bd=0)
                newpass_entry.place(x=40,y=200)

                Frame(window_1,width=250, height=2 , bg='Black').place(x=40,y=220)

                conpasswdLabel=Label(window_1, text="Confirm New Password", font=('arial',14,'bold'), bg='white',fg='Black')
                conpasswdLabel.place(x=40,y=260)

                connewpass_entry=Entry(window_1,width=25,fg="#36454F",font=('arial',11,'bold'),bd=0)
                connewpass_entry.place(x=40,y=290)

                Frame(window_1,width=250, height=2 , bg='Black').place(x=40,y=310)

                submitbutton=Button(window_1,text="SUBMIT",bd=0,bg='white',fg='Purple',font=("Open Sans",'18','bold'),width=19,cursor='hand2',activebackground='white',activeforeground='Purple',command=change_passwd)
                submitbutton.place(x=10,y=360)

                window_1.mainloop()

                
        def signup_page():
            root3.destroy()
            try:
                    import SIGNUP.py
            except ModuleNotFoundError:
                    pass
                
        def user_enter(event):
            if usernameEntry.get()=='Username':
                usernameEntry.delete(0,END)


        def pass_enter(event):
            if passwdEntry.get()=='Password':
                passwdEntry.delete(0,END)

        def hide():
            openeye.config(file=r'closeye.png')
            passwdEntry.config(show='*')
            eyeButton.config(command=show)

        def show():
            openeye.config(file=r'openeye.png')
            passwdEntry.config(show='')
            eyeButton.config(command=hide)

        def show_user_data(username):
            root4=Toplevel()
            root4.geometry("790x790+0+0")
            root4.configure(bg='#0A2647')
            root4.resizable(0,0)
            

            lbl_title=Label(root4, text="SOUNDARYA CENTRAL SCHOOL", font=("times new roman", 30, "bold"), fg="#2C74B3", bg="#0A2647")
            lbl_title.pack(fill="x")

            

            bgImage3=ImageTk.PhotoImage(file=r'Stu-Report-12.png')
            bgLabel3=Label(root4, image=bgImage3)
            bgLabel3.place(x=0,y=0)

                

            try:
                con=mysql.connector.connect(host='localhost', user='root', passwd='scs123')
                mycursor=con.cursor()
                mycursor.execute('USE students')
                mycursor.execute('SELECT * FROM studentsdata WHERE Student__name=%s', (username,))
                user_data=mycursor.fetchone()
            except Exception as e:
                messagebox.showerror('Error', f'Error: {e}')
            finally:
                con.close()

            if user_data:
                    personal_info_tree=ttk.Treeview(root4, columns=("Property", "Value"), show="headings", height=8)
                    personal_info_tree.heading("Property", text="Parameter", anchor="w")
                    personal_info_tree.heading("Value", text="Details", anchor="w")
                    personal_info_tree.place(x=80,y=180)

                    personal_info_tree.column("Property", width=300)  
                    personal_info_tree.column("Value", width=300) 

            labels_info=[f'Student name: {user_data[0]}',
                f'Roll no: {user_data[1]}',
                f'Class: {user_data[2]}',
                f'Email : {user_data[3]}',
                f'Phone no : {user_data[4]}',
                f'Address : {user_data[5]}',
                f'Weight : {user_data[6]}',
                f'Height : {user_data[7]}']

            for label_text in labels_info:
                property_name, property_value = label_text.split(":")
                personal_info_tree.insert("", "end", values=(property_name, property_value))

            # Marks Table
            marks_tree=ttk.Treeview(root4, columns=("Subject", "Marks"), show="headings", height=7)
            marks_tree.heading("Subject", text="Subject", anchor="w")
            marks_tree.heading("Marks", text="Marks", anchor="w")
            marks_tree.place(x=80,y=400)

            
            marks_tree.column("Subject", width=300)  
            marks_tree.column("Marks", width=300) 

            labels_marks=[
                ('English', user_data[8]),
                ('Physics', user_data[9]),
                ('Chemistry', user_data[10]),
                ('Maths', user_data[11]),
                ('Psychology', user_data[12]),
                ('Biology', user_data[13]),
                ('Computer', user_data[14]),
            ]

            for subject, marks in labels_marks:
                if marks is not None and marks != "":
                    marks_tree.insert("", "end", values=(subject, marks))

            # Remarks Table
            remarks_tree = ttk.Treeview(root4, columns=("Category", "Value"), show="headings", height=3)
            remarks_tree.heading("Category", text="Activities", anchor="w")
            remarks_tree.heading("Value", text="Grade", anchor="w")
            remarks_tree.place(x=80,y=600)

            remarks_tree.column("Category", width=300)
            remarks_tree.column("Value", width=300)

            remarks_tree.insert("", "end", values=("Student Remarks", user_data[15]))
            remarks_tree.insert("", "end", values=("Discipline", user_data[16]))
            remarks_tree.insert("", "end", values=("Attendance", user_data[17]))


            personal_info_tree.tag_configure('oddrow', background='#89CFF3', foreground='black')
            personal_info_tree.tag_configure('evenrow', background='#CDF5FD', foreground='black')

            marks_tree.tag_configure('oddrow', background='#89CFF3', foreground='black')
            marks_tree.tag_configure('evenrow', background='#CDF5FD', foreground='black')

            remarks_tree.tag_configure('oddrow', background='#89CFF3', foreground='black')
            remarks_tree.tag_configure('evenrow', background='#CDF5FD', foreground='black')


            for i, item in enumerate(personal_info_tree.get_children()):
                if i % 2==0:
                    personal_info_tree.item(item, tags=('evenrow',))
                else:
                    personal_info_tree.item(item, tags=('oddrow',))

            for i, item in enumerate(marks_tree.get_children()):
                if i % 2==0:
                    marks_tree.item(item, tags=('evenrow',))
                else:
                    marks_tree.item(item, tags=('oddrow',))

            for i, item in enumerate(remarks_tree.get_children()):
                if i % 2==0:
                        remarks_tree.item(item, tags=('evenrow',))
                else:
                        remarks_tree.item(item, tags=('oddrow',))

            
            root4.mainloop()
        

        #GUI!!
        root3=Toplevel()
        root3.geometry('990x660')
        root3.resizable(0,0)
        root3.title("LOGIN PAGE")
        bgImage=ImageTk.PhotoImage(file=r'PARENT LOGIN BG.png')
        bgLabel=Label(root3, image=bgImage)
        bgLabel.place(x=0,y=0)

        heading=Label(root3,text='USER LOGIN',font=('Microsoft Yahei UI Light',27,'bold'),bg='white',fg='darkgoldenrod1')
        heading.place(x=595,y=120)

        usernameEntry=Entry(root3,width=25,font=('Microsoft Yahei UI Light',13,'bold'),bd=0,fg='MediumPurple2')
        usernameEntry.place(x=579,y=210)
        usernameEntry.insert(0,'Username')
        usernameEntry.bind('<FocusIn>',user_enter)

        frame1=Frame(root3,width=275,height=3,bg='purple3')
        frame1.place(x=580,y=232)

        passwdEntry=Entry(root3,width=25,font=('Microsoft Yahei UI Light',13,'bold'),bd=0,fg='MediumPurple2')
        passwdEntry.place(x=579,y=280)
        passwdEntry.insert(0,'Password')
        passwdEntry.bind('<FocusIn>',pass_enter)

        frame2=Frame(root3,width=275,height=3,bg='purple3')
        frame2.place(x=580,y=302)

        openeye=PhotoImage(file=r'openeye.png')
        eyeButton=Button(root3,image=openeye,bd=0,bg='white',activebackground='white',cursor='hand2',command=hide)
        eyeButton.place(x=820,y=270)

        forgetButton=Button(root3,text='Forgot Password?',bd=0,bg='white',activebackground='white',cursor='hand2',font=('Microsoft Yahei UI Light',10,'bold'),fg='MediumPurple2',activeforeground='MediumPurple2',command=forget_pass)
        forgetButton.place(x=735,y=315)

        loginButton=Button(root3,text='Login',font=('Open Sans',18,'bold'),bd=0,fg='white',bg='Purple',activeforeground='white',activebackground='MediumPurple3',cursor='hand2',width=17,command=login_user)
        loginButton.place(x=580,y=370)

        orLabel=Label(root3,text='--------------- OR ---------------',font=('Open Sans',16),fg='MediumPurple2',bg='white')
        orLabel.place(x=580,y=450)

        signupLabel=Label(root3,text="Don't have an account?",font=('Open Sans',14,'bold'),fg='MediumPurple2',bg='white')
        signupLabel.place(x=600,y=500)


        newaccountButton=Button(root3,text='Create New Account',font=('Open Sans',12,'bold underline'),bd=0,fg='white',bg='Purple',activeforeground='white',activebackground='MediumPurple3',cursor='hand2',command=signup_page)
        newaccountButton.place(x=630,y=530)
        root3.mainloop()

def selection():
        n_root=Tk()
        n_root.geometry('500x280+0+0')
        n_root.resizable(0,0)
        bgImage3=ImageTk.PhotoImage(file=r'selection.png')
        bgLabel3=Label(n_root, image=bgImage3)
        bgLabel3.place(x=0,y=0)
        

        
        bt1=Button(n_root, text='Class 11',font=('Open Sans', 20, 'bold'), bd=0, fg='white', bg='#363062',activeforeground='#823223', activebackground='#2e718c', cursor='hand2', width=17, command=loginclass11)
        bt1.place(x=25, y=100)
        bt2=Button(n_root, text='Class 12',font=('Open Sans', 20, 'bold'), bd=0, fg='white', bg='#363062',activeforeground='#823223', activebackground='#2e718c', cursor='hand2', width=17, command=loginclass12)
        bt2.place(x=25, y=170)
        n_root.mainloop()
selection()
