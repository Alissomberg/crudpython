from tkinter import *

cor01 = '#FFFFFF'
cor02 = "#F80C0C"
cor03 = "#15FF00"
cor04 = "#C7F9FF"
cor05 = "#DADADA"
cor06 = "#000000"

janela = Tk()
janela.geometry('1366x768')
janela.title('Biblioteca')
janela.configure(background=cor04)
janela.resizable(width=FALSE, height=FALSE)

# Divisão janela
janela_cima = Frame(janela, width=400, height=90,bg=cor01,relief='flat')
janela_cima.grid(row=0,column=0)

janela_esquerda = Frame(janela, width=400, height=768,bg=cor05,relief='flat')
janela_esquerda.grid(row=1,column=0, padx=0, pady=1, sticky=NSEW)

janela_direita = Frame(janela, width=580, height=90,bg=cor05,relief='flat')
janela_direita.grid(row=0,column=1, rowspan=2, padx=1, pady=0,sticky=NSEW)

# Label Janela de cima
nome_cima = Label(janela_cima, text='Gestão de Biblioteca',anchor=NW, font=('Ivy 15 bold'),fg=cor06,bg=cor01,relief='flat')
nome_cima.place(x=95,y=20)

# Configurando Frame esquerda

janela.mainloop()