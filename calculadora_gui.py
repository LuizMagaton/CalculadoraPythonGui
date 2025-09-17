import tkinter as tk
import math

def click(botao):
    atual = visor.get()
    if botao == "C":
        visor.set("0")
    elif botao == "<":
        visor.set(atual[:-1] if len(atual) > 1 else "0")
    elif botao == "=":
        try:
            resultado = str(eval(atual))
            visor.set(resultado)
        except:
            visor.set("Erro")
    elif botao == "√":
        try:
            resultado = str(math.sqrt(float(atual)))
            visor.set(resultado)
        except:
            visor.set("Erro")
    elif botao == "^":
        visor.set(atual + "**")
    else:
        if atual == "0":
            visor.set(botao)
        else:
            visor.set(atual + botao)

root = tk.Tk()
root.title("Calculadora Tk")
root.resizable(False, False)
root.config(bg="#1e1e1e")

visor = tk.StringVar(value="0")

display = tk.Entry(
    root, textvariable=visor, font=("Arial", 22),
    justify="right", bd=5, relief="flat",
    bg="#1e1e1e", fg="white"
)
display.grid(row=0, column=0, columnspan=4, sticky="nsew", pady=5, padx=5)

botoes = [
    ["C", "(", ")", "<"],
    ["7", "8", "9", "*"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "=", "/"],
    ["^", "√" , "" , ""]
]

for i, linha in enumerate(botoes, start=1):
    for j, botao in enumerate(linha):
        if botao != "":
            tk.Button(
                root, text=botao, font=("Arial", 16, "bold"),
                bg="black", fg="white",
                activebackground="gray20", activeforeground="cyan",
                relief="flat", command=lambda b=botao: click(b)
            ).grid(row=i, column=j, sticky="nsew", padx=1, pady=1)

for i in range(len(botoes) + 1):
    root.grid_rowconfigure(i, weight=1, minsize=60)
for j in range(4):
    root.grid_columnconfigure(j, weight=1, minsize=60)

root.mainloop()
