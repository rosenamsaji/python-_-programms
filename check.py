import tkinter
from tkinter import*
from tkinter import messagebox
def getdata():
    if course.get()=="python":
        data=course.get()
        messagebox.showinfo("message",data)
    if course.get()=="java":
        data=course1.get()
        messagebox.showinfo("message",data)
    if course.get()=="c":
        data=course.get()
        messagebox.showinfo("message",data)
root=tkinter.Tk()
root.geometry("500x500")
root.title("Checkbox")
course=StringVar()
py=Checkbutton(root,text="python",width=15,variable=course,onvalue="python",padx=10,pady=10) 
py.pack()
ja=Checkbutton(root,text="java",width=15,variable=course,onvalue="java",padx=10,pady=10)
ja.pack()
c=Checkbutton(root,text="c",width=15,variable=course,onvalue="c",padx=10,pady=10)
c.pack()
btn=Button(root,text="Submit",width=20,pady=15,bg="skyblue",command=getdata)
btn.pack()
root.mainloop()
