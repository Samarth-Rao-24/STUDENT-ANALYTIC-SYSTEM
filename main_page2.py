from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
import mysql.connector
from tkinter import messagebox
import tkinter as tk
import matplotlib.pyplot as plt

   
class Students:
    def __init__(self,root):
        self.root=root
        self.root.geometry("1530x790+0+0")
        self.root.resizable(0,0)
        self.root.title("STUDENT DATA PANEL")
        self.root.configure(bg="#3C4048")
        
        #variables
        self.name=StringVar()
        self.rollno=StringVar()
        self.classs=StringVar(value='11')
        self.email=StringVar()
        self.phone=StringVar()
        self.adress=StringVar()
        self.weight=StringVar()
        self.height=StringVar()
        self.e=StringVar()
        self.ph=StringVar()
        self.ch=StringVar()
        self.mh=StringVar()
        self.pph=StringVar()
        self.b=StringVar()
        self.c=StringVar()
        self.st=StringVar()
        self.d=StringVar()
        self.ad=StringVar()
        self.var_com_search=StringVar()
        self.var_search=StringVar()


        def add_data():
            if (self.name.get()=="" or
                self.rollno.get()=="" or
                self.classs=="" or
                self.email=="" or
                self.phone=="" or
                self.adress=="" or
                self.weight=="" or
                self.height=="" or
                self.e=="" or
                self.ph=="" or
                self.ch=="" or
                self.st=="" or
                self.d=="" or
                self.ad==""):
                messagebox.showerror("Error", "All fields are required")
            else:
                try:
                    con=mysql.connector.connect(host="localhost",user="root",passwd="scs123",database="students")
                    cur1=con.cursor()
                    cur1.execute("insert into studentsdata values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)",
                                 (self.name.get(),
                                  self.rollno.get(),
                                  self.classs.get(),
                                  self.email.get(),
                                  self.phone.get(),
                                  self.adress.get(),
                                  self.weight.get(),
                                  self.height.get(),
                                  self.e.get(),
                                  self.ph.get(),
                                  self.ch.get(),
                                  self.mh.get(),
                                  self.pph.get(),
                                  self.b.get(),
                                  self.c.get(),
                                  self.st.get(),
                                  self.d.get(),
                                  self.ad.get()))
                    con.commit()
                    self.fetch_data()
                    con.close()
                    messagebox.showinfo("Success", "Students data has been inserted", parent=self.root)
                except Exception as es:
                    messagebox.showerror("Error", f"Due To:{str(es)}", parent=self.root)
        def update_data():
            if (self.name.get()=="" or
            self.rollno.get()=="" or
            self.classs.get()=="" or
            self.email.get()=="" or
            self.phone.get()==""):
                messagebox.showerror("Error", "All fields are required")
            else:
                try:
                    update=messagebox.askyesno("update", "Are you sure to update!", parent=self.root)
                    if update > 0:
                        con=mysql.connector.connect(host="localhost", user="root", passwd="scs123", database="students")
                        cur1=con.cursor()
                        cur1.execute("UPDATE studentsdata SET Student_name=%s, Class=%s, Email=%s, Phone_no=%s, Address=%s, Height=%s, Weight=%s, English=%s, Physics=%s, Chemistry=%s, Maths=%s, Psychology=%s, Biology=%s, Computer=%s, Student_Remarks=%s, Discipline=%s, Attendance=%s WHERE Roll_no=%s ",
                                        (self.name.get(),
                                        self.classs.get(),
                                        self.email.get(),
                                        self.phone.get(),
                                        self.adress.get(),
                                        self.height.get(),
                                        self.weight.get(),
                                        self.e.get(),
                                        self.ph.get(),
                                        self.ch.get(),
                                        self.mh.get(),
                                        self.pph.get(),
                                        self.b.get(),
                                        self.c.get(),
                                        self.st.get(),
                                        self.d.get(),
                                        self.ad.get(),
                                        self.rollno.get()
                                        ))
                        con.commit()
                        con.close()
                        self.fetch_data()
                        messagebox.showinfo("Success", "Student data successfully updated", parent=self.root)
                    else:
                        if not update:
                            return
                except Exception as es:
                    messagebox.showerror("Error", f"Due To:{str(es)}", parent=self.root)
                    
        def delete_data():
            if self.rollno.get()=="":
                messagebox.showerror("Error", "All fields are required", parent=self.root)
            else:
                try:
                    Delete=messagebox.askyesno("Delete", "Are you sure to delete this data")
                    if Delete > 0:
                        con=mysql.connector.connect(host="localhost", user="root", passwd="scs123", database="students")
                        cur1=con.cursor()

                        
                        cur1.execute("SELECT Email FROM studentsdata WHERE Roll_no=%s", (self.rollno.get(),))
                        email=cur1.fetchone()[0]

                        
                        sql_studentdata="DELETE FROM studentsdata WHERE Roll_no=%s"
                        value_studentdata=(self.rollno.get(),)
                        cur1.execute(sql_studentdata, value_studentdata)

                        
                        con_userdata=mysql.connector.connect(host="localhost", user="root", passwd="scs123", database="userdata")
                        cur_userdata=con_userdata.cursor()
                        sql_userdata="DELETE FROM data WHERE Email=%s"
                        value_userdata=(email,)
                        cur_userdata.execute(sql_userdata, value_userdata)
                        
                        con.commit()
                        con_userdata.commit()

                        self.fetch_data()

                        con.close()
                        con_userdata.close()

                        messagebox.showinfo("Delete", "Your data has been deleted", parent=self.root)
                    else:
                        if not Delete:
                            return
                except Exception as es:
                    messagebox.showerror("Error", f"Due To:{str(es)}", parent=self.root)
            
        
        def reset():
            self.name.set("")
            self.rollno.set("")
            self.email.set("")
            self.phone.set("")
            self.adress.set("")
            self.weight.set("")
            self.height.set("")
            self.e.set("")
            self.ph.set("")
            self.ch.set("")
            self.mh.set("")
            self.pph.set("")
            self.b.set("")
            self.c.set("")
            self.st.set("")
            self.d.set("")
            self.ad.set("")
            return
        

        def search_data():
            if self.var_com_search.get()=="" or self.var_search.get()=="":
                messagebox.showerror("Error", "Please select option")
            else:
                try:
                    con=mysql.connector.connect(host="localhost", user="root", passwd="scs123", database="students")
                    cur1=con.cursor()
                    cur1.execute(" select* from studentsdata where " +str(self.var_com_search.get())+" LIKE '%"+str(self.var_search.get())+"%'")
                    rows=cur1.fetchall()
                    if len(rows)!=0:
                        self.student_table.delete(*self.student_table.get_children())
                        for i in rows:
                            self.student_table.insert("",END, values=i)
                        con.commit()
                    con.close()
                except Exception as es:
                    messagebox.showerror("Error", f"Due To:{str(es)}", parent=self.root)

        def open_new_window1():
            try:
                root.destroy()
                exec(open("main_page1.py").read())
            except Exception as e:
                messagebox.showerror('Error', f'Error opening main_page1.py: {e}')

        def main_window():
            root.destroy()
            import Main_page
                

        lbl_title=Label(self.root, text="STUDENT DATA FOR CLASS 11", font=("times new roman", 37, "bold"), fg="#00ABB3", bg="#3C4048")
        lbl_title.place(x=0, y=0, width=1530, height=50)

        Manage_frame=Frame(self.root, bd=2, relief=RIDGE, bg="#3C4048")
        Manage_frame.place(x=15, y=55, width=1500, height=700)

        #left frame
        DataLeftFrame=LabelFrame(Manage_frame, bd=4, relief=RIDGE, padx=2, text="STUDENT DETAILS", font=("times new roman", 12, "bold"), fg="#00ABB3", bg="#3C4048")
        DataLeftFrame.place(x=40, y=10, width=700, height=675)

        #Personal info frame
        personal_info=LabelFrame(DataLeftFrame, bd=4, relief=RIDGE, padx=2, text="PERSONAL INFO", font=("times new roman", 12, "bold"), fg="#00ABB3", bg="#3C4048")
        personal_info.place(x=25, y=8, width=640, height=200)
        
        pname=Label(personal_info, font=("arial", 12, "bold"), text="Student name:", bg="#3C4048",fg="#c5c6c7")
        pname.grid(row=0, column=0, sticky=W, padx=2, pady=7)
        pname_entry=ttk.Entry(personal_info, font=("arial", 12, "bold"), textvariable= self.name, width=20)
        pname_entry.grid(row=0, column=1, sticky=W, padx=2, pady=7)

        prollno=Label(personal_info, font=("arial", 12, "bold"), text="Roll no:", bg="#3C4048",fg="#c5c6c7")
        prollno.grid(row=0, column=2, sticky=W, padx=2, pady=7)
        prollno_entry=ttk.Entry(personal_info, font=("arial", 12, "bold"), textvariable=self.rollno ,width=20)
        prollno_entry.grid(row=0, column=3, sticky=W, padx=2, pady=7)

        pclass=Label(personal_info, font=("arial", 12, "bold"), text="Class:", bg="#3C4048", fg="#c5c6c7")
        pclass.grid(row=1, column=0, sticky=W, padx=2, pady=7)
        pclass_label=Label(personal_info, font=("arial", 12, "bold"), textvariable=self.classs, width=18,bg="white")
        pclass_label.grid(row=1, column=1, sticky=W, padx=2, pady=7)

        pemail=Label(personal_info, font=("arial", 12, "bold"), text="Email:", bg="#3C4048",fg="#c5c6c7")
        pemail.grid(row=1, column=2, sticky=W, padx=2, pady=7)
        pemail_entry=ttk.Entry(personal_info, font=("arial", 12, "bold"), textvariable=self.email, width=20)
        pemail_entry.grid(row=1, column=3, sticky=W, padx=2, pady=7)

        pphone=Label(personal_info, font=("arial", 12, "bold"), text="Phone no:", bg="#3C4048",fg="#c5c6c7")
        pphone.grid(row=2, column=0, sticky=W, padx=2, pady=7)
        pphone_entry=ttk.Entry(personal_info, font=("arial", 12, "bold"), textvariable=self.phone, width=20)
        pphone_entry.grid(row=2, column=1, sticky=W, padx=2, pady=7)

        paddress=Label(personal_info, font=("arial", 12, "bold"), text="Address:", bg="#3C4048",fg="#c5c6c7")
        paddress.grid(row=2, column=2, sticky=W, padx=2, pady=7)
        paddress_entry=ttk.Entry(personal_info, font=("arial", 12, "bold"), textvariable=self.adress, width=20)
        paddress_entry.grid(row=2, column=3, sticky=W, padx=2, pady=7)

        pweight=Label(personal_info, font=("arial", 12, "bold"), text="Weight:", bg="#3C4048",fg="#c5c6c7")
        pweight.grid(row=3, column=0, sticky=W, padx=2, pady=7)
        pweight_entry=ttk.Entry(personal_info, font=("arial", 12, "bold"),textvariable=self.weight, width=20)
        pweight_entry.grid(row=3, column=1, sticky=W, padx=2, pady=7)

        pheight=Label(personal_info, font=("arial", 12, "bold"), text="Height:", bg="#3C4048",fg="#c5c6c7")
        pheight.grid(row=3, column=2, sticky=W, padx=2, pady=7)
        pheight_entry=ttk.Entry(personal_info, font=("arial", 12, "bold"), textvariable=self.height, width=20)
        pheight_entry.grid(row=3, column=3, sticky=W, padx=2, pady=7)


        #Academics info frame
        academic_info=LabelFrame(DataLeftFrame, bd=4, relief=RIDGE, padx=2, text="ACADEMIC", font=("times new roman", 12, "bold"), fg="#00ABB3", bg="#3C4048")
        academic_info.place(x=25, y=227, width=640, height=200)

        pex=Label(academic_info, font=("arial", 12, "bold"), text="Marks:", bg="#3C4048",fg="#c5c6c7")
        pex.grid(row=0,column=0,sticky=W,padx=2,pady=7)

        pe=Label(academic_info, font=("arial", 12, "bold"), text="English:", bg="#3C4048",fg="#c5c6c7")
        pe.grid(row=0, column=2, sticky=W, padx=2, pady=7)
        pe_entry=ttk.Entry(academic_info, font=("arial", 12, "bold"), textvariable=self.e, width=20)
        pe_entry.grid(row=0, column=3, sticky=W, padx=2, pady=7)

        pph=Label(academic_info, font=("arial", 12, "bold"), text="Physics:", bg="#3C4048",fg="#c5c6c7")
        pph.grid(row=1, column=0, sticky=W, padx=2, pady=7)
        pph_entry=ttk.Entry(academic_info, font=("arial", 12, "bold"), textvariable=self.ph, width=20)
        pph_entry.grid(row=1, column=1, sticky=W, padx=2, pady=7)

        pch=Label(academic_info, font=("arial", 12, "bold"), text="Chemistry:", bg="#3C4048",fg="#c5c6c7")
        pch.grid(row=1, column=2, sticky=W, padx=2, pady=7)
        pch_entry=ttk.Entry(academic_info, font=("arial", 12, "bold"), textvariable=self.ch, width=20)
        pch_entry.grid(row=1, column=3, sticky=W, padx=2, pady=7)

        pmh=Label(academic_info, font=("arial", 12, "bold"), text="Maths:", bg="#3C4048",fg="#c5c6c7")
        pmh.grid(row=2, column=0, sticky=W, padx=2, pady=7)
        pmh_entry=ttk.Entry(academic_info, font=("arial", 12, "bold"), textvariable=self.mh, width=20)
        pmh_entry.grid(row=2, column=1, sticky=W, padx=2, pady=7)

        ppc=Label(academic_info, font=("arial", 12, "bold"), text="Pscychology:", bg="#3C4048",fg="#c5c6c7")
        ppc.grid(row=2, column=2, sticky=W, padx=2, pady=7)
        ppc_entry=ttk.Entry(academic_info, font=("arial", 12, "bold"), textvariable=self.pph, width=20)
        ppc_entry.grid(row=2, column=3, sticky=W, padx=2, pady=7)

        pb=Label(academic_info, font=("arial", 12, "bold"), text="Biology:", bg="#3C4048",fg="#c5c6c7")
        pb.grid(row=3, column=0, sticky=W, padx=2, pady=7)
        pb_entry=ttk.Entry(academic_info, font=("arial", 12, "bold"), textvariable=self.b, width=20)
        pb_entry.grid(row=3, column=1, sticky=W, padx=2, pady=7)

        pc=Label(academic_info, font=("arial", 12, "bold"), text="Computer:", bg="#3C4048",fg="#c5c6c7")
        pc.grid(row=3, column=2, sticky=W, padx=2, pady=7)
        pc_entry=ttk.Entry(academic_info, font=("arial", 12, "bold"), textvariable=self.c, width=20)
        pc_entry.grid(row=3, column=3, sticky=W, padx=2, pady=7)


        #Activities info frame
        co_info=LabelFrame(DataLeftFrame, bd=4, relief=RIDGE, padx=2, text="REMARKS", font=("times new roman", 12, "bold"), fg="#00ABB3", bg="#3C4048")
        co_info.place(x=25, y=440, width=640, height=150)

        pst=Label(co_info, font=("arial", 12, "bold"), text="Student Remarks:", bg="#3C4048",fg="#c5c6c7")
        pst.grid(row=0, column=0, sticky=W, padx=2, pady=7)
        pst_entry=ttk.Entry(co_info, font=("arial", 12, "bold"), textvariable=self.st, width=20)
        pst_entry.grid(row=0, column=1, sticky=W, padx=2, pady=7)

        pd=Label(co_info, font=("arial", 12, "bold"), text="Discipline:", bg="#3C4048",fg="#c5c6c7")
        pd.grid(row=1, column=0, sticky=W, padx=2, pady=7)
        pd_entry=ttk.Entry(co_info, font=("arial", 12, "bold"), textvariable=self.d, width=20)
        pd_entry.grid(row=1, column=1, sticky=W, padx=2, pady=7)

        pad=Label(co_info, font=("arial", 12, "bold"), text="Attendence:", bg="#3C4048",fg="#c5c6c7")
        pad.grid(row=2, column=0, sticky=W, padx=2, pady=7)
        pad_entry=ttk.Entry(co_info, font=("arial", 12, "bold"), textvariable=self.ad, width=20)
        pad_entry.grid(row=2, column=1, sticky=W, padx=2, pady=7)


        #Buttons Frame
        btn_frame=Frame(DataLeftFrame, bd=2, relief=RIDGE, bg="#3C4048")
        btn_frame.place(x=28, y=600, width=635, height=38)

        btn1=Button(btn_frame, text="Save", command=add_data, font=("arial", 11, "bold"), width=16, bg="#B2B2B2", fg="black")
        btn1.grid(row=0, column=0, padx=1)
        btn2=Button(btn_frame, text="Update", command=update_data, font=("arial", 11, "bold"), width=16, bg="#B2B2B2", fg="black")
        btn2.grid(row=0, column=1, padx=1)
        btn3=Button(btn_frame, text="Delete", command=delete_data, font=("arial", 11, "bold"), width=16, bg="#B2B2B2", fg="black")
        btn3.grid(row=0, column=2, padx=1)
        btn4=Button(btn_frame, text="Reset", command=reset, font=("arial", 11, "bold"), width=17, bg="#B2B2B2", fg="black")
        btn4.grid(row=0, column=3, padx=1)

        
        #Right Frame
        DataRightFrame=LabelFrame(Manage_frame, bd=4, relief=RIDGE, padx=2, text="SHOWCASE", font=("times new roman", 12, "bold"), fg="#00ABB3", bg="#3C4048")
        DataRightFrame.place(x=750, y=10, width=700, height=675)

        extra_frame=LabelFrame(DataRightFrame, bd=4, relief=RIDGE, padx=2, text="Buttons", font=("times new roman", 12, "bold"), fg="#00ABB3", bg="#3C4048")
        extra_frame.place(x=25, y=10, width=640, height=200)
        
        

        searchFrame=LabelFrame(DataRightFrame, bd=4, relief=RIDGE, padx=2, text="SEARCH STUDENT INFO", font=("times new roman", 12, "bold"), fg="#00ABB3", bg="#3C4048")
        searchFrame.place(x=25, y=240, width=640, height=70)
        
        searchby=Label(searchFrame, font=("times new roman", 12, "bold"), text="Search by:",fg="white", bg="#B2B2B2")
        searchby.grid(row=0, column=0, sticky=W, padx=2, pady=7)

        com_txt_search=ttk.Combobox(searchFrame, textvariable=self.var_com_search, state="readonly", font=("times new roman", 12, "bold"), width=18)
        com_txt_search['value']=("Select Option", "Student_name", "Roll_no", "Phone_no")
        com_txt_search.current(0)
        com_txt_search.grid(row=0, column=1, sticky=W, padx=5)

        
        txt_search=ttk.Entry(searchFrame, textvariable=self.var_search, width=17, font=("times new roman", 12, "bold"))
        txt_search.grid(row=0, column=3, padx=5)

        btn5=Button(searchFrame, text="Search",command=search_data, font=("arial", 11, "bold"), width=10, bg="#B2B2B2", fg="black")
        btn5.grid(row=0, column=4, padx=5)
        btn6=Button(searchFrame, text="Showall",command=self.fetch_data, font=("arial", 11, "bold"), width=10, bg="#B2B2B2", fg="black")
        btn6.grid(row=0, column=5, padx=5)
        btn7= Button(extra_frame, text="Display Bar Chart", command=self.display_bar_chart, font=("arial", 11, "bold"), width=20, bg="#B2B2B2", fg="black")
        btn7.grid(row=0, column=7,padx=10,pady=5)
        btn8= Button(extra_frame, text="Class 12", command=open_new_window1, font=("arial", 11, "bold"), width=20, bg="#B2B2B2", fg="black")
        btn8.grid(row=0, column=8,padx=10,pady=5)
        btn9= Button(extra_frame, text="Back", command=main_window, font=("arial", 11, "bold"), width=20, bg="#B2B2B2", fg="black")
        btn9.grid(row=0, column=9,padx=10,pady=5)


        #student table
        table_frame=Frame(DataRightFrame, bd=4, relief=RIDGE,bg="#c5c6c7")
        table_frame.place(x=25, y=310, width=640, height=325)

        scroll_x=ttk.Scrollbar(table_frame, orient=HORIZONTAL)
        scroll_y=ttk.Scrollbar(table_frame, orient=VERTICAL)
        self.student_table=ttk.Treeview(table_frame, column=("Student name", "Roll no", "Class", "Email", "Phone no", "Address", "Weight", "Height", "English", "Physics", "Chemistry", "Maths", "Psychology", "Biology", "Computer", "Student Remarks", "Discipline", "Attendance"), xscrollcommand=scroll_x.set, yscrollcommand=scroll_y.set)
        
        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)

        scroll_x.config(command=self.student_table.xview)
        scroll_y.config(command=self.student_table.yview)

        self.student_table.heading("Student name", text="Student name")
        self.student_table.heading("Class", text="Class")
        self.student_table.heading("Roll no", text="Roll no")
        self.student_table.heading("Email", text="Email")
        self.student_table.heading("Phone no", text="Phone no")
        self.student_table.heading("Address", text="Address")
        self.student_table.heading("Height", text="Height")
        self.student_table.heading("Weight", text="Weight")
        self.student_table.heading("English", text="English")
        self.student_table.heading("Physics", text="Physics")
        self.student_table.heading("Chemistry", text="Chemistry")
        self.student_table.heading("Maths", text="Maths")
        self.student_table.heading("Psychology", text="Psychology")
        self.student_table.heading("Biology", text="Biology")
        self.student_table.heading("Computer", text="Computer")
        self.student_table.heading("Student Remarks", text="Student Remarks")
        self.student_table.heading("Discipline", text="Discipline")
        self.student_table.heading("Attendance", text="Attendance")

        self.student_table["show"]="headings"

        self.student_table.column("Student name", width=100)
        self.student_table.column("Class", width=100)
        self.student_table.column("Roll no", width=100)
        self.student_table.column("Email", width=100)
        self.student_table.column("Phone no", width=100)
        self.student_table.column("Address", width=100)
        self.student_table.column("Height", width=100)
        self.student_table.column("Weight", width=100)
        self.student_table.column("English", width=100)
        self.student_table.column("Physics", width=100)
        self.student_table.column("Chemistry", width=100)
        self.student_table.column("Maths", width=100)
        self.student_table.column("Psychology", width=100)
        self.student_table.column("Biology", width=100)
        self.student_table.column("Computer", width=100)
        self.student_table.column("Student Remarks", width=100)
        self.student_table.column("Discipline", width=100)
        self.student_table.column("Attendance", width=100)
    

        self.student_table.pack(fill=BOTH, expand=1)
        self.student_table.bind("<ButtonRelease>", self.get_cursor)
        self.fetch_data()

    def fetch_data(self):
        con=mysql.connector.connect(host="localhost", user="root", passwd="scs123", database="students")
        cur1=con.cursor()
        cur1.execute("select* from studentsdata")
        data=cur1.fetchall()
        if len(data)!=0:
            self.student_table.delete(*self.student_table.get_children())
            for i in data:
                self.student_table.insert("", END, values=i)
            con.commit()
        con.close()
        return
    def get_cursor(self,event=""):
        cursor_row=self.student_table.focus()
        content=self.student_table.item(cursor_row)
        data=content["values"]

        self.name.set(data[0])
        self.rollno.set(data[1])
        self.classs.set(data[2])
        self.email.set(data[3])
        self.phone.set(data[4])
        self.adress.set(data[5])
        self.weight.set(data[6])
        self.height.set(data[7])
        self.e.set(data[8])
        self.ph.set(data[9])
        self.ch.set(data[10])
        self.mh.set(data[11])
        self.pph.set(data[12])
        self.b.set(data[13])
        self.c.set(data[14])
        self.st.set(data[15])
        self.d.set(data[16])
        self.ad.set(data[17])
        return


    def display_bar_chart(self):
        con=mysql.connector.connect(host="localhost", user="root", passwd="scs123", database="students")
        cur=con.cursor()
        cur.execute("SELECT English, Physics, Chemistry, Maths, Psychology, Biology, Computer FROM studentsdata  WHERE Roll_no = %s", (self.rollno.get(),))
        row=cur.fetchone()
        con.close()

        if row:
            subjects=['English', 'Physics', 'Chemistry']
            marks=[]

            for mark in row[:3]:
                try:
                    marks.append(float(mark))
                except ValueError:
                    marks.append(0.0)

            optional_subjects=['Maths','Psychology','Biology','Computer']
            colors=['#F3D1F4','#F5FCC1','#BAE5E5','#98D6EA','#E5D4FF','#9BE8D8','cyan']

            for i, mark in enumerate(row[3:]):
                try:
                    marks.append(float(mark))
                    subjects.append(optional_subjects[i])
                except ValueError:
                    pass

            plt.figure(figsize=(8, 4))
            plt.bar(subjects, marks,color=colors)
            plt.xlabel('Subjects')
            plt.ylabel('Marks')
            plt.title(self.name.get())
            plt.show()
        else:
            messagebox.showerror("Error", "Student not found")

    
if __name__=="__main__":
    root=Tk()
    obj=Students(root)
    root.mainloop()
    
