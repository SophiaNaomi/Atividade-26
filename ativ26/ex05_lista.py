import tkinter as tk
from tkinter import messagebox

def atualizar_total():
    total.config(text=f"Itens: {lista.size()}")

def adicionar():
    item = entrada.get().strip()

    if item == "":
        messagebox.showwarning(
            "Atenção",
            "Digite um item para adicionar!"
        )

    elif item in lista.get(0, tk.END):
        messagebox.showwarning(
            "Atenção",
            "Esse item já está na lista!"
        )

    else:
        lista.insert(tk.END, item)
        entrada.delete(0, tk.END)

    atualizar_total()

def remover():
    selecionado = lista.curselection()

    if selecionado:
        lista.delete(selecionado[0])
    else:
        messagebox.showinfo(
            "Atenção",
            "Selecione um item para remover!"
        )

    atualizar_total()

def limpar_lista():
    resposta = messagebox.askyesno(
        "Confirmar",
        "Deseja apagar todos os itens?"
    )

    if resposta:
        lista.delete(0, tk.END)

    atualizar_total()

janela = tk.Tk()
janela.title("Lista de Compras")
janela.geometry("350x400")

label = tk.Label(janela, text="Digite um item:")
label.grid(row=0, column=0, padx=10, pady=10)

entrada = tk.Entry(janela)
entrada.grid(row=0, column=1, padx=10, pady=10)

botao_adicionar = tk.Button(
    janela,
    text="Adicionar",
    command=adicionar
)
botao_adicionar.grid(row=1, column=0, columnspan=2, pady=5)

lista = tk.Listbox(janela, width=35, height=12)
lista.grid(row=2, column=0, columnspan=2, padx=10, pady=10)

botao_remover = tk.Button(
    janela,
    text="Remover selecionado",
    command=remover
)
botao_remover.grid(row=3, column=0, columnspan=2, pady=5)

botao_limpar = tk.Button(
    janela,
    text="Limpar lista",
    command=limpar_lista
)
botao_limpar.grid(row=4, column=0, columnspan=2, pady=5)

total = tk.Label(janela, text="Itens: 0")
total.grid(row=5, column=0, columnspan=2, pady=10)

janela.mainloop()