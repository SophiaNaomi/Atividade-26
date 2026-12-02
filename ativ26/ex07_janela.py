import tkinter as tk

def atualizar_visual():
    cor = cor_fundo.get()
    tamanho = tamanho_letra.get()

    janela.config(bg=cor)

    if negrito.get():
        estilo = "bold"
    else:
        estilo = "normal"

    texto.config(
        bg=cor,
        font=("Arial", tamanho, estilo)
    )

    escolha.config(
        text=f"Cor: {cor} · Letra: {tamanho}"
    )

def restaurar():
    cor_fundo.set("lightblue")
    tamanho_letra.set(16)
    negrito.set(False)

    atualizar_visual()

janela = tk.Tk()
janela.title("Mudando o Visual")
janela.geometry("400x450")

cor_fundo = tk.StringVar(value="lightblue")
tamanho_letra = tk.IntVar(value=16)
negrito = tk.BooleanVar(value=False)

texto = tk.Label(
    janela,
    text="Este é o meu texto",
    font=("Arial", 16),
    bg="lightblue"
)
texto.grid(row=0, column=0, columnspan=2, pady=20)

label_cor = tk.Label(
    janela,
    text="Escolha a cor de fundo:",
    bg="lightblue"
)
label_cor.grid(row=1, column=0, sticky="w", padx=20)

tk.Radiobutton(
    janela,
    text="Azul claro",
    variable=cor_fundo,
    value="lightblue",
    command=atualizar_visual,
    bg="lightblue"
).grid(row=2, column=0, sticky="w", padx=20)

tk.Radiobutton(
    janela,
    text="Verde claro",
    variable=cor_fundo,
    value="lightgreen",
    command=atualizar_visual,
    bg="lightblue"
).grid(row=3, column=0, sticky="w", padx=20)

tk.Radiobutton(
    janela,
    text="Amarelo",
    variable=cor_fundo,
    value="lightyellow",
    command=atualizar_visual,
    bg="lightblue"
).grid(row=4, column=0, sticky="w", padx=20)

tk.Radiobutton(
    janela,
    text="Rosa",
    variable=cor_fundo,
    value="pink",
    command=atualizar_visual,
    bg="lightblue"
).grid(row=5, column=0, sticky="w", padx=20)

label_tamanho = tk.Label(
    janela,
    text="Escolha o tamanho da letra:",
    bg="lightblue"
)
label_tamanho.grid(row=1, column=1, sticky="w", padx=10)

tk.Radiobutton(
    janela,
    text="Pequena (12)",
    variable=tamanho_letra,
    value=12,
    command=atualizar_visual,
    bg="lightblue"
).grid(row=2, column=1, sticky="w")

tk.Radiobutton(
    janela,
    text="Média (16)",
    variable=tamanho_letra,
    value=16,
    command=atualizar_visual,
    bg="lightblue"
).grid(row=3, column=1, sticky="w")

tk.Radiobutton(
    janela,
    text="Grande (22)",
    variable=tamanho_letra,
    value=22,
    command=atualizar_visual,
    bg="lightblue"
).grid(row=4, column=1, sticky="w")

check_negrito = tk.Checkbutton(
    janela,
    text="Negrito",
    variable=negrito,
    command=atualizar_visual,
    bg="lightblue"
)
check_negrito.grid(row=6, column=0, columnspan=2, pady=10)

escolha = tk.Label(
    janela,
    text="Cor: lightblue · Letra: 16",
    bg="lightblue"
)
escolha.grid(row=7, column=0, columnspan=2, pady=10)

botao_restaurar = tk.Button(
    janela,
    text="Restaurar",
    command=restaurar
)
botao_restaurar.grid(row=8, column=0, columnspan=2, pady=10)

janela.mainloop()