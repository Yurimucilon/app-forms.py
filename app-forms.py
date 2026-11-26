import sqlite3
import tkinter as tk
from tkinter import messagebox


def inicializar_banco():
  """Cria o banco de dados e a tabela de clientes se não existirem."""
  conexao = sqlite3.connect("clientes.db")
  cursor = conexao.cursor()
  cursor.execute("""
        CREATE TABLE IF NOT EXISTS clientes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            email TEXT NOT NULL,
            telefone TEXT NOT NULL
        )
    """)
  conexao.commit()
  conexao.close()


def salvar_cliente():
  """Valida os campos e salva os dados do cliente no banco de dados SQLite."""
  nome = entry_nome.get().strip()
  email = entry_email.get().strip()
  telefone = entry_telefone.get().strip()

  if not nome or not email or not telefone:
    messagebox.showwarning(
        "Aviso", "Por favor, preencha todos os campos antes de salvar!"
    )
    return

  try:
    conexao = sqlite3.connect("clientes.db")
    cursor = conexao.cursor()
    cursor.execute(
        "INSERT INTO clientes (nome, email, telefone) VALUES (?, ?, ?)",
        (nome, email, telefone),
    )
    conexao.commit()
    conexao.close()
    messagebox.showinfo("Sucesso", "Cliente cadastrado com sucesso!")
    limpar_formulario()
  except Exception as e:
    messagebox.showerror("Erro", f"Erro ao salvar: {e}")


def limpar_formulario():
  """Limpa todos os campos do formulário."""
  entry_nome.delete(0, tk.END)
  entry_email.delete(0, tk.END)
  entry_telefone.delete(0, tk.END)
  entry_nome.focus()


def visualizar_clientes():
  """Abre uma nova janela exibindo todos os clientes cadastrados no banco de dados."""
  try:
    conexao = sqlite3.connect("clientes.db")
    cursor = conexao.cursor()
    cursor.execute("SELECT id, nome, email, telefone FROM clientes")
    clientes = cursor.fetchall()
    conexao.close()

    # Cria uma nova janela (Toplevel)
    janela_visualizacao = tk.Toplevel(root)
    janela_visualizacao.title("Clientes Cadastrados")
    janela_visualizacao.geometry("450x300")

    # Título na nova janela
    label_titulo = tk.Label(
        janela_visualizacao,
        text="Lista de Clientes Cadastrados",
        font=("Arial", 12, "bold"),
    )
    label_titulo.pack(pady=10)

    # Caixa de texto com barra de rolagem para exibir os registros
    text_area = tk.Text(janela_visualizacao, wrap=tk.WORD, width=52, height=12)
    text_area.pack(padx=10, pady=5)

    if not clientes:
      text_area.insert(tk.END, "Nenhum cliente cadastrado até o momento.")
    else:
      for cliente in clientes:
        linha = (
            f"ID: {cliente[0]} | Nome: {cliente[1]}\nE-mail: {cliente[2]}"
            f" | Tel: {cliente[3]}\n"
            + "-" * 45
            + "\n"
        )
        text_area.insert(tk.END, linha)

    # Deixa a caixa de texto apenas para leitura
    text_area.config(state=tk.DISABLED)

  except Exception as e:
    messagebox.showerror("Erro", f"Não foi possível carregar os dados: {e}")


# Inicializa o banco de dados
inicializar_banco()

# Configuração da Interface Principal (Tkinter)
root = tk.Tk()
root.title("Cadastro de Clientes")
root.geometry("380x340")
root.resizable(False, False)

pad = {"padx": 15, "pady": 5}

tk.Label(root, text="Nome:", font=("Arial", 10, "bold")).pack(
    anchor="w", **pad
)
entry_nome = tk.Entry(root, width=45)
entry_nome.pack(**pad)

tk.Label(root, text="E-mail:", font=("Arial", 10, "bold")).pack(
    anchor="w", **pad
)
entry_email = tk.Entry(root, width=45)
entry_email.pack(**pad)

tk.Label(root, text="Telefone:", font=("Arial", 10, "bold")).pack(
    anchor="w", **pad
)
entry_telefone = tk.Entry(root, width=45)
entry_telefone.pack(**pad)

# Frame para os botões
frame_botoes = tk.Frame(root)
frame_botoes.pack(pady=15)

btn_salvar = tk.Button(
    frame_botoes,
    text="Salvar",
    bg="#4CAF50",
    fg="white",
    font=("Arial", 9, "bold"),
    width=10,
    command=salvar_cliente,
)
btn_salvar.pack(side=tk.LEFT, padx=5)

btn_limpar = tk.Button(
    frame_botoes,
    text="Limpar",
    bg="#f44336",
    fg="white",
    font=("Arial", 9, "bold"),
    width=10,
    command=limpar_formulario,
)
btn_limpar.pack(side=tk.LEFT, padx=5)

btn_visualizar = tk.Button(
    frame_botoes,
    text="Visualizar",
    bg="#2196F3",
    fg="white",
    font=("Arial", 9, "bold"),
    width=10,
    command=visualizar_clientes,
)
btn_visualizar.pack(side=tk.LEFT, padx=5)

root.mainloop()
