import tkinter as tk
from tkinter import font

def calcular_soma():
    try:
        a = float(entry_a.get())
        b = float(entry_b.get())
        resultado = a + b
        label_resultado.config(text=f"Resultado: {resultado}", fg="blue")
    except ValueError:
        label_resultado.config(text="Erro: Digite apenas números!", fg="red")

def limpar_campos():
    entry_a.delete(0, tk.END)
    entry_b.delete(0, tk.END)
    label_resultado.config(text="Resultado: ", fg="blue")

# --- Configuração da Janela ---
root = tk.Tk()
root.title("MVP Calculadora - Acessível")
root.geometry("450x400")

# Fonte padrão
fonte_padrao = font.Font(family="Arial", size=12)

# Título
tk.Label(root, text="Calculadora de Soma", font=("Arial", 16, "bold")).pack(pady=10)

# Inputs
tk.Label(root, text="Valor A:", font=fonte_padrao).pack()
entry_a = tk.Entry(root, font=fonte_padrao)
entry_a.pack(pady=5)

tk.Label(root, text="Valor B:", font=fonte_padrao).pack()
entry_b = tk.Entry(root, font=fonte_padrao)
entry_b.pack(pady=5)

# Botões de Ação (Calcular e Limpar)
frame_botoes = tk.Frame(root)
frame_botoes.pack(pady=15)

btn_calcular = tk.Button(frame_botoes, text="Calcular Soma", font=fonte_padrao, command=calcular_soma, bg="#4CAF50", fg="white")
btn_calcular.pack(side=tk.LEFT, padx=5)

btn_limpar = tk.Button(frame_botoes, text="Limpar", font=fonte_padrao, command=limpar_campos, bg="#f44336", fg="white")
btn_limpar.pack(side=tk.LEFT, padx=5)

# Resultado
label_resultado = tk.Label(root, text="Resultado: ", font=("Arial", 14, "bold"), fg="blue")
label_resultado.pack(pady=10)

# --- RECURSO DE ACESSIBILIDADE ---
def aumentar_fonte():
    tamanho_atual = fonte_padrao.cget("size")
    fonte_padrao.configure(size=tamanho_atual + 2)

def diminuir_fonte():
    tamanho_atual = fonte_padrao.cget("size")
    if tamanho_atual > 8:
        fonte_padrao.configure(size=tamanho_atual - 2)

frame_acessibilidade = tk.Frame(root)
frame_acessibilidade.pack(pady=10)

tk.Button(frame_acessibilidade, text="A+ (Aumentar Fonte)", command=aumentar_fonte, bg="#2196F3", fg="white").pack(side=tk.LEFT, padx=5)
tk.Button(frame_acessibilidade, text="A- (Diminuir Fonte)", command=disminuir_fonte if 'disminuir_fonte' in locals() else diminuir_fonte, bg="#2196F3", fg="white").pack(side=tk.LEFT, padx=5)

root.mainloop()