from tkinter import *

window = Tk()
window.title("Calculator App")
window.geometry("400x400")

frame = Frame(master=window,height=200,width = 360,bg="lightgreen")
label1 = Label(frame,text="First number",bg="black",fg= "white",width = 12)
label2 = Label(frame,text="Second number",bg="black",fg= "white",width = 12)
#label3 = Label(frame,text="Math symbol",bg="black",fg= "white",width = 12)

number1 = Entry()
number2 = Entry()

def addition():
    firstnumber = number1.get()
    secondnumber = number2.get()
    print(firstnumber)
    print(secondnumber)
    answer = int(firstnumber)+int(secondnumber)
    textbox.insert(END,"Addition:")
    textbox.insert(END,answer)
    textbox.insert(END,"\n")
def subtraction():
    firstnumber = number1.get()
    secondnumber = number2.get()
    print(firstnumber)
    print(secondnumber)
    answer = int(firstnumber)-int(secondnumber)
    textbox.insert(END,"Subtraction:") 
    textbox.insert(END,answer)
    textbox.insert(END,"\n")
textbox = Text(bg = "white",fg = "black",height="10")
button = Button(text="Addition",command=addition,bg = "grey")
button1 = Button(text="Subtraction",command=subtraction,bg = "grey")

def multiplication():
    firstnumber = number1.get()
    secondnumber = number2.get()
    print(firstnumber)
    print(secondnumber)
    answer = int(firstnumber)*int(secondnumber)
    textbox.insert(END,"Multiplication:") 
    textbox.insert(END,answer)
    textbox.insert(END,"\n")

button3 = Button(text="Multiplication",command=multiplication,bg = "grey")

def division():
    firstnumber = number1.get()
    secondnumber = number2.get()
    print(firstnumber)
    print(secondnumber)
    answer = int(firstnumber)/int(secondnumber)
    textbox.insert(END,"Division:") 
    textbox.insert(END,answer)
    textbox.insert(END,"\n")

button4 = Button(text="Division",command=division,bg = "grey")


frame.place(x=20,y=0)
label1.place(x=20,y=20)
number1.place(x=150,y=20)
label2.place(x=20,y=80)
number2.place(x=150,y=80)


textbox.place(x=130,y=210)
button.place(x=10,y=210)
button1.place(x=10,y=240)
button3.place(x=10,y=300)
button4.place(x=10,y=340)
window.mainloop()