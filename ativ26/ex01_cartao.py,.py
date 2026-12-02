import tkinter as tk

janela = tk.Tk()
janela.title("Cartão de Visita")
janela.geometry("360x200")
janela.config(bg="lightpink")

texto1 = tk.Label(janela, text="Sophia", fg="Gray", font=("Arial", 18, "bold"))
texto1.place(x=140, y=50)

texto2 = tk.Label(janela, text="Informática", fg="Blue", font=("Arial", 12, "bold"))
texto2.place(x=138, y=100)

texto3 = tk.Label(janela, text="Etec Alberto Santos Dumont", fg="Green", font=("Arial", 12, "bold"))
texto3.place(x=65, y=130)

faixa = tk.Frame(janela, bg="purple", height=45)
faixa.pack(fill="x")

tk.Button(janela, text="Fechar", command=janela.destroy).place(x=160, y=165)
janela.resizable(False, False)
janela.mainloop()
