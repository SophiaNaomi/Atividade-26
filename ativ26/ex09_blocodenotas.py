import tkinter as tk
from tkinter import messagebox

def contar_palavras():
    conteudo = texto.get("1.0", "end-1c")

    if conteudo.strip() == "":
        messagebox.showwarning(
            "Atenção",
            "Não há nada escrito!"
        )
    else:
        palavras = len(conteudo.split())
        caracteres = len(conteudo)

        messagebox.showinfo(
            "Contagem",
            f"Quantidade de palavras: {palavras}\n"
            f"Quantidade de caracteres: {caracteres}"
        )

        total.config(text=f"Caracteres: {caracteres}")

def maiusculas():
    conteudo = texto.get("1.0", "end-1c")

    if conteudo.strip() == "":
        messagebox.showwarning(
            "Atenção",
            "Não há nada escrito!"
        )
    else:
        texto.delete("1.0", "end")
        texto.insert("1.0", conteudo.upper())

def limpar():
    resposta = messagebox.askyesno(
        "Confirmar",
        "Deseja apagar todo o texto?"
    )

    if resposta:
        texto.delete("1.0", "end")
        total.config(text="Caracteres: 0")

def sair():
    resposta = messagebox.askyesno(
        "Sair",
        "Deseja realmente sair?"
    )

    if resposta:
        janela.destroy()

janela = tk.Tk()
janela.title("Bloco de Notas")
janela.geometry("500x400")

titulo = tk.Label(
    janela,
    text="Meu Bloco de Notas",
    font=("Arial", 16, "bold")
)
titulo.pack(pady=10)

texto = tk.Text(
    janela,
    width=50,
    height=12
)
texto.pack(padx=10, pady=10)

frame_botoes = tk.Frame(janela)
frame_botoes.pack(pady=10)

botao_contar = tk.Button(
    frame_botoes,
    text="Contar palavras",
    command=contar_palavras
)
botao_contar.grid(row=0, column=0, padx=5)

botao_maiusculas = tk.Button(
    frame_botoes,
    text="Maiúsculas",
    command=maiusculas
)
botao_maiusculas.grid(row=0, column=1, padx=5)

botao_limpar = tk.Button(
    frame_botoes,
    text="Limpar",
    command=limpar
)
botao_limpar.grid(row=0, column=2, padx=5)

botao_sair = tk.Button(
    frame_botoes,
    text="Sair",
    command=sair
)
botao_sair.grid(row=0, column=3, padx=5)

total = tk.Label(
    janela,
    text="Caracteres: 0"
)
total.pack(pady=5)

janela.mainloop()