from tkinter import *
import tkinter as tk
import requests
import math
import random
import webbrowser
brick=0

root = Tk()
link = "https://docs.google.com/forms/d/e/1FAIpQLSeO5S-mc57iZJ-MCxg45HPQ5szyDJMKGusIhA6I8Bzynp7P3w/viewform?usp=sharing&ouid=105270097560634474463"

def brian():
    global brick
    briant = tk.Toplevel(root)
    briant.geometry("250x600")
    tk.Label(briant, text="what sport do you like?").pack()
    tk.Button(briant, text="pickle", width=10, background="#FF00FF", command=lambda:brian2(1)).pack(pady=2)
    tk.Button(briant, text="cricket", width=10, background="#00F0F0",  command=lambda:brian2(2)).pack(pady=2)
    tk.Button(briant, text="handball", width=10, background="#FF00FF", command=lambda:brian2(3)).pack(pady=2)
    tk.Button(briant, text="basketball", width=10, background="#FFFF00", command=lambda:brian2(4)).pack(pady=2)
    tk.Button(briant, text="soccer", width=10, background="#00F0F0",  command=lambda:brian2(5)).pack(pady=2)
    tk.Button(briant, text="tennis", width=10, background="#FF00FF", command=lambda:brian2(6)).pack(pady=2)
    tk.Button(briant, text="badminton", width=10, background="#FFFF00", command=lambda:brian2(7)).pack(pady=2)
    tk.Button(briant, text="throw ball", width=10, background="#00F0F0",  command=lambda:brian2(8)).pack(pady=2)
    tk.Button(briant, text="swimmingball", width=10, background="#FF00FF", command=lambda:brian2(9)).pack(pady=2)
    tk.Button(briant, text="volleyball", width=10, background="#FFFF00", command=lambda:brian2(10)).pack(pady=2)
    tk.Button(briant, text="dogwalkingball", width=10, background="#00F0F0", command=lambda:brian2(11)).pack(pady=2)
    tk.Button(briant, text="silent ball", width=10, background="#FF00FF", command=lambda:brian2(12)).pack(pady=2)
    tk.Button(briant, text="hockey", width=10, background="#FFFF00", command=lambda:brian2(13)).pack(pady=2)
    tk.Button(briant, text="ping pongball", width=10, background="#00F0F0",  command=lambda:brian2(14)).pack(pady=2)
    tk.Button(briant, text="golf", width=10, background="#FF00FF", command=lambda:brian2(15)).pack(pady=2)
    tk.Button(briant, text="rugby", width=10, background="#FFFF00", command=lambda:brian2(16)).pack(pady=2)
    tk.Button(briant, text="netball", width=10, background="#00F0F0",  command=lambda:brian2(17)).pack(pady=2)
    tk.Button(briant, text="nukemball", width=10, background="#FF00FF", command=lambda:brian2(18)).pack(pady=2)

def brian2(eg):
    global brick
    brick+=eg
    briant = tk.Toplevel(root)
    briant.geometry("250x200")
    tk.Label(briant, text="why is that your preference?").pack()
    tk.Button(briant, text="i play it sometimes", width=21, background="#FF00FF", command=lambda:brian3(1)).pack(pady=2)
    tk.Button(briant, text="i always wanted to try it", width=21, background="#00F0F0",  command=lambda:brian3(2)).pack(pady=2)
    tk.Button(briant, text="the name sounds interesting", width=21, background="#FF00FF", command=lambda:brian3(3)).pack(pady=2)
    tk.Button(briant, text="i chose randomly", width=21, background="#00F0F0",  command=lambda:brian3(-200)).pack(pady=2)

def brian3(eg):
    global brick
    brick+=eg
    briant = tk.Toplevel(root)
    briant.geometry("250x200")
    tk.Label(briant, text="what is your name?").pack()
    tk.Entry(briant, width=30, font=("Arial", 12)).pack()
    tk.Button(briant, text="submit", width=21, background="#00F0F0",  command=lambda:brian4()).pack(pady=2)
    
def brian4():
    global brick
    briant = tk.Toplevel(root)
    briant.geometry("250x200")
    tk.Label(briant, text="what is your phone number?").pack()
    tk.Entry(briant, width=30, font=("Arial", 12)).pack()
    tk.Button(briant, text="submit", width=21, background="#00F0F0",  command=lambda:brian5()).pack(pady=2)

def brian5():
    global brick
    briant = tk.Toplevel(root)
    briant.geometry("250x200")
    tk.Label(briant, text="sigma boy").pack()    
    
root.title("Poodog Sports Form")
root.geometry("450x250")
title = Label(root, text= "Poodog Sports Applications", font=("arial", 24, "bold"))
title.pack()
sub = Label(root, text= "Are you up for a sporting event?", font=("arial", 15))
sub.pack()
cl = Label(root, text= "Click the 'Get Started' button to get started!", font=("arial", 9))
cl.pack()
gg = Button(root, text="Get Started", background="#00FF00", font=("arial", 11, "bold"), width=30, height=3, command=brian)
gg.pack(pady=4, padx=1)
rg = Button(root, text="Hell Nah", background="#FF0000", font=("arial", 11, "bold"), width=30, height=3, command=lambda:root.destroy())
rg.pack(pady=4, padx=1)
root.mainloop()