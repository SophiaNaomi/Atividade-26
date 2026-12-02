import tkinter as tk
from tkinter import messagebox

def ler_numeros():
    try:
        n1 = float(entrada1.get().replace(",", "."))
        n2 = float(entrada2.get().replace(",", "."))

        return n1, n2

    except ValueError:
        messagebox.showerror(
            "Erro",
            "Digite dois números válidos!"
        )
        return None

def mostrar_resultado(n1, operador, n2, resultado):
    valor = f"{resultado:g}"

    texto_resultado.config(
        text=f"Resultado: {valor}"
    )

    historico.config(
        text=f"Última conta: {n1:g} {operador} {n2:g} = {valor}"
    )

def somar():
    numeros = ler_numeros()

    if numeros is not None:
        n1, n2 = numeros
        resultado = n1 + n2
        mostrar_resultado(n1, "+", n2, resultado)

def subtrair():
    numeros = ler_numeros()

    if numeros is not None:
        n1, n2 = numeros
        resultado = n1 - n2
        mostrar_resultado(n1, "-", n2, resultado)

def multiplicar():
    numeros = ler_numeros()

    if numeros is not None:
        n1, n2 = numeros
        resultado = n1 * n2
        mostrar_resultado(n1, "×", n2, resultado)

def dividir():
    numeros = ler_numeros()

    if numeros is not None:
        n1, n2 = numeros

        if n2 == 0:
            messagebox.showwarning(
                "Atenção",
                "Não é possível dividir por zero!"
            )
        else:
            resultado = n1 / n2
            mostrar_resultado(n1, "÷", n2, resultado)

def potencia():
    numeros = ler_numeros()

    if numeros is not None:
        n1, n2 = numeros
        resultado = n1 ** n2
        mostrar_resultado(n1, "**", n2, resultado)

def limpar():
    entrada1.delete(0, tk.END)
    entrada2.delete(0, tk.END)

    texto_resultado.config(text="Resultado: ")
    historico.config(text="Última conta: ")

    entrada1.focus()

janela = tk.Tk()
janela.title("Calculadora")
janela.geometry("400x400")

label1 = tk.Label(janela, text="Número 1:")
label1.grid(row=0, column=0, padx=10, pady=10)

entrada1 = tk.Entry(janela)
entrada1.grid(row=0, column=1, padx=10, pady=10)

label2 = tk.Label(janela, text="Número 2:")
label2.grid(row=1, column=0, padx=10, pady=10)

entrada2 = tk.Entry(janela)
entrada2.grid(row=1, column=1, padx=10, pady=10)

frame_operacoes = tk.Frame(janela)
frame_operacoes.grid(row=2, column=0, columnspan=2, pady=15)

tk.Button(
    frame_operacoes,
    text="+",
    width=5,
    command=somar
).grid(row=0, column=0, padx=5)

tk.Button(
    frame_operacoes,
    text="-",
    width=5,
    command=subtrair
).grid(row=0, column=1, padx=5)

tk.Button(
    frame_operacoes,
    text="×",
    width=5,
    command=multiplicar
).grid(row=0, column=2, padx=5)

tk.Button(
    frame_operacoes,
    text="÷",
    width=5,
    command=dividir
).grid(row=0, column=3, padx=5)

tk.Button(
    frame_operacoes,
    text="Potência",
    width=10,
    command=potencia
).grid(row=1, column=0, columnspan=4, pady=10)

frame_resultado = tk.Frame(janela)
frame_resultado.grid(row=3, column=0, columnspan=2, pady=10)

texto_resultado = tk.Label(
    frame_resultado,
    text="Resultado: ",
    font=("Arial", 14, "bold")
)
texto_resultado.pack(pady=5)

historico = tk.Label(
    frame_resultado,
    text="Última conta: "
)
historico.pack(pady=5)

botao_limpar = tk.Button(
    frame_resultado,
    text="Limpar",
    command=limpar
)
botao_limpar.pack(pady=10)

janela.mainloop()