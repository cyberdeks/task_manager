import tkinter as tk
import sqlite3

conexao = sqlite3.connect("tarefas.db")
cursor = conexao.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS tarefas(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    tarefa TEXT,
    status TEXT
)
""")

conexao.commit()

def adicionar_tarefa():
    tarefa = entrada_tarefa.get()
    if tarefa == "":
        return

    status = "Pendente"

    cursor.execute("""
    INSERT INTO tarefas (tarefa, status)
    VALUES (?, ?)
    """, (tarefa, status))

    conexao.commit()
    entrada_tarefa.delete(0, tk.END)
    listar_tarefas()

def listar_tarefas():
    lista_tarefas.delete(0, tk.END)

    cursor.execute("SELECT id, tarefa, status FROM tarefas")
    resultados = cursor.fetchall()

    for tarefa in resultados:
        lista_tarefas.insert(tk.END, f"{tarefa[0]} | {tarefa[1]} | {tarefa[2]}")

def concluir_tarefa():
    selecionado = lista_tarefas.curselection()
    if selecionado:
        item = lista_tarefas.get(selecionado)
        partes = item.split("|")
        id_tarefa = partes[0].strip()

        cursor.execute("""
        UPDATE tarefas SET status = ?
        WHERE id = ?
        """, ("Concluído", id_tarefa))

        conexao.commit()
        listar_tarefas()

def excluir_tarefa():
    selecionado = lista_tarefas.curselection()
    if selecionado:
        item = lista_tarefas.get(selecionado)
        partes = item.split("|")
        id_tarefa = partes[0].strip()

        cursor.execute("""
        DELETE FROM tarefas
        WHERE id = ?
        """, (id_tarefa,))

        conexao.commit()
        listar_tarefas()

janela = tk.Tk()
janela.title("Gerenciador de Tarefas")

largura = 300
altura = 450
largura_tela = janela.winfo_screenwidth()
altura_tela = janela.winfo_screenheight()
pos_x = int(largura_tela / 2 - largura / 2)
pos_y = int(altura_tela / 2 - altura / 2)
janela.geometry(f"{largura}x{altura}+{pos_x}+{pos_y}")

label_tarefa = tk.Label(janela, text="Tarefa")
label_tarefa.pack()
entrada_tarefa = tk.Entry(janela)
entrada_tarefa.pack(pady=10)

botao_adicionar = tk.Button(janela, text="Adicionar Tarefa", command=adicionar_tarefa)
botao_adicionar.pack(pady=5)

botao_listar = tk.Button(janela, text="Mostrar Tarefas", command=listar_tarefas)
botao_listar.pack(pady=5)

botao_concluir = tk.Button(janela, text="Concluir Tarefa", command=concluir_tarefa)
botao_concluir.pack(pady=5)

botao_excluir = tk.Button(janela, text="Excluir Tarefa", command=excluir_tarefa)
botao_excluir.pack(pady=5)

lista_tarefas = tk.Listbox(janela, width=40)
lista_tarefas.pack(pady=10)

listar_tarefas()
janela.mainloop()