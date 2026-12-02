import tkinter as tk
from tkinter import messagebox

def calcular_total():
    total = 0
    selecionados = 0

    if hamburguer.get():
        total += 18
        selecionados += 1

    if batata.get():
        total += 10
        selecionados += 1

    if refrigerante.get():
        total += 6
        selecionados += 1

    if suco.get():
        total += 7
        selecionados += 1

    if selecionados == 0:
        messagebox.showwarning(
            "Atenção",
            "Selecione pelo menos um item!"
        )
        return

    if gorjeta.get():
        total += total * 0.10

    valor = f"{total:.2f}".replace(".", ",")

    resultado.config(text=f"Total: R$ {valor}")

def novo_pedido():
    hamburguer.set(False)
    batata.set(False)
    refrigerante.set(False)
    suco.set(False)
    gorjeta.set(False)

    resultado.config(text="")

janela = tk.Tk()
janela.title("Pedido de Lanchonete")
janela.geometry("350x380")

titulo = tk.Label(
    janela,
    text="CARDÁPIO",
    font=("Arial", 16, "bold")
)
titulo.grid(row=0, column=0, columnspan=2, pady=10)

hamburguer = tk.BooleanVar()
batata = tk.BooleanVar()
refrigerante = tk.BooleanVar()
suco = tk.BooleanVar()
gorjeta = tk.BooleanVar()

check_hamburguer = tk.Checkbutton(
    janela,
    text="Hambúrguer - R$ 18,00",
    variable=hamburguer
)
check_hamburguer.grid(row=1, column=0, sticky="w", padx=20)

check_batata = tk.Checkbutton(
    janela,
    text="Batata frita - R$ 10,00",
    variable=batata
)
check_batata.grid(row=2, column=0, sticky="w", padx=20)

check_refrigerante = tk.Checkbutton(
    janela,
    text="Refrigerante - R$ 6,00",
    variable=refrigerante
)
check_refrigerante.grid(row=3, column=0, sticky="w", padx=20)

check_suco = tk.Checkbutton(
    janela,
    text="Suco - R$ 7,00",
    variable=suco
)
check_suco.grid(row=4, column=0, sticky="w", padx=20)

check_gorjeta = tk.Checkbutton(
    janela,
    text="Adicionar gorjeta de 10%",
    variable=gorjeta
)
check_gorjeta.grid(row=5, column=0, sticky="w", padx=20, pady=10)

botao_calcular = tk.Button(
    janela,
    text="Calcular total",
    command=calcular_total
)
botao_calcular.grid(row=6, column=0, pady=10)

botao_novo = tk.Button(
    janela,
    text="Novo pedido",
    command=novo_pedido
)
botao_novo.grid(row=7, column=0, pady=5)

resultado = tk.Label(
    janela,
    text="",
    font=("Arial", 14, "bold")
)
resultado.grid(row=8, column=0, pady=10)

janela.mainloop()