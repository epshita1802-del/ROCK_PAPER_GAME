from tkinter import *
import random
def b1():
    action (0)
def b2():
    action (1)
def b3():
    action (2)

def action (i):
    objlst=["Rock","Paper","Scissors"]
    rn=random.randint(0,2)
    ch=i
    user['text']='user choice:'+objlst[i]
    com['text']='comp choice:'+objlst[rn]

    if ch==rn:
        lbl['text']='its a draw!'
    elif((ch==0 and rn==2)or (ch==1 and rn==0) or(ch==2 and rn==1)):
        lbl['text']="You won!:)"

    else:
        lbl['text']='You lost! :('

app=Tk()
app.geometry('400x500')
app.config(bg='beige')

rock=PhotoImage(file="rock.png")
paper=PhotoImage(file="paper.png")
sci=PhotoImage(file="sci.png")

Label(text="Choose one",bg='white',fg='brown',font=16).grid(row=0,column=1,columnspan=3,padx=30,pady=10)
Button(image=rock,command=b1,bg='beige').grid(row=1,column=1,pady=20,padx=30)
Button(image=paper ,command=b2,bg='beige').grid(row=1,column=2,pady=20,padx=30)
Button(image=sci,command=b3,bg='beige').grid(row=1,column=3,pady=20,padx=30)

Label(text="ROCK",bg='white',fg='black').grid(row=2,column=1,padx=30)        
Label(text="PAPER",bg='white',fg='black').grid(row=2,column=2,padx=30)            
Label(text="SCISSOR",bg='white',fg='black').grid(row=2,column=3,padx=30)

user=Label(bg='white',fg='black',font=8)
user.grid(row=3,column=1,columnspan=3)
com=Label(bg='white',fg='black',font=8)
com.grid(row=4,column=1,columnspan=3)
lbl=Label(bg='white',fg='black',font=8)
lbl.grid(row=5,column=1,columnspan=3)
