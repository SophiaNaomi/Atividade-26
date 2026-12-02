import tkinter as tk
from tkinter import messagebox

contador = 0

def atualizar_tela():
    cor = "red" if contador >=10 else "black"
    label_numero.config(text=str(contador), fg=cor)

def somar():
    global contador

    if contador < 10:
        contador += 1
    cor = "red" if contador >= 10 else "black"
    label_numero.config(text=str(contador), fg=cor)

    if contador == 10:
        messagebox.showinfo("Aviso", "Você chegou a 10!")

def subtrair():
    global contador
    if contador > 0:
        contador -= 1 
        cor = "red" if contador >= 10 else "black"
        label_numero.config(text=str(contador), fg=cor)
             
def zerar():
    global contador 
    contador = 0
    atualizar_tela()

janela = tk.Tk()
janela.title("Contador de Cliques")
janela.geometry("500x300")

label_numero = tk.Label(janela, text="0", font=("Arial", 48, "bold"), fg="black")
label_numero.pack(pady=20)

frame_botoes = tk.Frame(janela)
frame_botoes.pack(pady=10)

btn_menos = tk.Button(frame_botoes, text="-1", font=("Arial", 16), width=8, command=subtrair)
btn_menos.pack(side="left", padx=10)

btn_mais = tk.Button(frame_botoes, text="+1", font=("Arial", 16), width=8, command=somar)
btn_mais.pack(side="left", padx=10)

btn_zerar = tk.Button(frame_botoes, text="Zerar", font=("Arial", 16), width=8, command=zerar)
btn_zerar.pack(side="left", padx=10)

janela.mainloop()