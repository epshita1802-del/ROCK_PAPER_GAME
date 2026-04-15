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
app.geometry('600x600')
app.config(bg='black')

rock=PhotoImage(file="rock.png")
paper=PhotoImage(file="paper.png")
sci=PhotoImage(file="sci.png")

Label(text="Choose one",bg='black',fg="yellow",width=60,font="Algerian 19").pack()
Button(image=rock,command=b1,bg="yellow").pack(pady=10,padx=30)
Label(text="ROCK",bg='black',fg='yellow',width=10,font="Algerian 15").pack(padx=30)        
Button(image=paper ,command=b2,bg='yellow').pack(pady=10,padx=30)
Label(text="PAPER",bg='black',fg='yellow',width=10,font="Algerian 15").pack(padx=30)
Button(image=sci,command=b3,bg='yellow').pack(pady=10,padx=30)
Label(text="SCISSOR",bg='black',fg='yellow',width=10,font="Algerian 15").pack(padx=30)
user=Label(bg='black',fg='yellow',font="Algerian 15")
user.pack()
com=Label(bg='black',fg='yellow',font="Algerian 15")
com.pack()
lbl=Label(bg='black',fg='yellow',font="Algerian 15")
lbl.pack()

