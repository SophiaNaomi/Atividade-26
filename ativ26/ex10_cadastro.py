import tkinter as tk
from tkinter import ttk, messagebox

def validar():
    nome = entrada_nome.get().strip()
    turma = turma_var.get()
    periodo = periodo_var.get()

    if nome == "":
        messagebox.showwarning(
            "Atenção",
            "Digite o nome completo do aluno!"
        )
        return False

    if turma == "":
        messagebox.showwarning(
            "Atenção",
            "Selecione uma turma!"
        )
        return False

    if periodo == "":
        messagebox.showwarning(
            "Atenção",
            "Selecione um período!"
        )
        return False

    if not regras.get():
        messagebox.showwarning(
            "Atenção",
            "Você precisa aceitar as regras!"
        )
        return False

    return True

def cadastrar():
    if validar():
        nome = entrada_nome.get().strip()
        turma = turma_var.get()
        periodo = periodo_var.get()

        selecionados = [
            nome_interesse
            for nome_interesse, var in interesses
            if var.get()
        ]

        if len(selecionados) == 0:
            interesses_texto = "Nenhum"
        else:
            interesses_texto = ", ".join(selecionados)

        messagebox.showinfo(
            "Cadastro realizado",
            f"Nome: {nome}\n"
            f"Turma: {turma}\n"
            f"Período: {periodo}\n"
            f"Interesses: {interesses_texto}"
        )

        lista_alunos.insert(
            tk.END,
            f"{nome} - {turma}"
        )

def limpar():
    entrada_nome.delete(0, tk.END)

    turma_var.set("")
    periodo_var.set("")

    programacao.set(False)
    redes.set(False)
    design.set(False)

    regras.set(False)

    entrada_nome.focus()

def sair():
    resposta = messagebox.askyesno(
        "Sair",
        "Deseja realmente sair?"
    )

    if resposta:
        janela.destroy()

def remover():
    selecionado = lista_alunos.curselection()

    if selecionado:
        lista_alunos.delete(selecionado[0])
    else:
        messagebox.showinfo(
            "Atenção",
            "Selecione um aluno para remover!"
        )

janela = tk.Tk()
janela.title("Ficha de Cadastro de Aluno")
janela.geometry("450x650")
janela.resizable(False, False)

turma_var = tk.StringVar(value="")
periodo_var = tk.StringVar(value="")

programacao = tk.BooleanVar()
redes = tk.BooleanVar()
design = tk.BooleanVar()

regras = tk.BooleanVar()

titulo = tk.Label(
    janela,
    text="CADASTRO DE ALUNO",
    font=("Arial", 16, "bold")
)
titulo.grid(row=0, column=0, columnspan=2, pady=15)

label_nome = tk.Label(janela, text="Nome completo:")
label_nome.grid(row=1, column=0, sticky="w", padx=15, pady=5)

entrada_nome = tk.Entry(janela, width=35)
entrada_nome.grid(row=1, column=1, padx=10, pady=5)

label_turma = tk.Label(janela, text="Turma:")
label_turma.grid(row=2, column=0, sticky="w", padx=15, pady=5)

combo_turma = ttk.Combobox(
    janela,
    textvariable=turma_var,
    values=["1MI", "1MA", "1ML"],
    state="readonly",
    width=32
)
combo_turma.grid(row=2, column=1, padx=10, pady=5)

label_periodo = tk.Label(janela, text="Período:")
label_periodo.grid(row=3, column=0, sticky="w", padx=15, pady=5)

tk.Radiobutton(
    janela,
    text="Manhã",
    variable=periodo_var,
    value="Manhã"
).grid(row=3, column=1, sticky="w")

tk.Radiobutton(
    janela,
    text="Tarde",
    variable=periodo_var,
    value="Tarde"
).grid(row=4, column=1, sticky="w")

tk.Radiobutton(
    janela,
    text="Noite",
    variable=periodo_var,
    value="Noite"
).grid(row=5, column=1, sticky="w")

label_interesses = tk.Label(
    janela,
    text="Áreas de interesse:"
)
label_interesses.grid(row=6, column=0, sticky="w", padx=15, pady=5)
tk.Checkbutton(
    janela,
    text="Programação",
    variable=programacao
).grid(row=6, column=1, sticky="w")

tk.Checkbutton(
    janela,
    text="Redes",
    variable=redes
).grid(row=7, column=1, sticky="w")

tk.Checkbutton(
    janela,
    text="Design",
    variable=design
).grid(row=8, column=1, sticky="w")

interesses = [
    ("Programação", programacao),
    ("Redes", redes),
    ("Design", design)
]

tk.Checkbutton(
    janela,
    text="Li e aceito as regras",
    variable=regras
).grid(row=9, column=0, columnspan=2, pady=10)

frame_botoes = tk.Frame(janela)
frame_botoes.grid(row=10, column=0, columnspan=2, pady=10)

tk.Button(
    frame_botoes,
    text="Cadastrar",
    command=cadastrar
).grid(row=0, column=0, padx=5)

tk.Button(
    frame_botoes,
    text="Limpar",
    command=limpar
).grid(row=0, column=1, padx=5)

tk.Button(
    frame_botoes,
    text="Sair",
    command=sair
).grid(row=0, column=2, padx=5)

label_lista = tk.Label(
    janela,
    text="Alunos cadastrados:",
    font=("Arial", 11, "bold")
)
label_lista.grid(row=11, column=0, columnspan=2, pady=5)

lista_alunos = tk.Listbox(
    janela,
    width=45,
    height=6
)
lista_alunos.grid(row=12, column=0, columnspan=2, padx=10, pady=5)

tk.Button(
    janela,
    text="Remover selecionado",
    command=remover
).grid(row=13, column=0, columnspan=2, pady=10)

entrada_nome.focus()

janela.mainloop()