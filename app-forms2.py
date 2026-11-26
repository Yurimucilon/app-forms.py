import sqlite3
import tkinter as tk
from tkinter import messagebox, ttk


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

  if nome and email and telefone:
    conexao = sqlite3.connect("clientes.db")
    cursor = conexao.cursor()
    cursor.execute(
        "INSERT INTO clientes (nome, email, telefone) VALUES (?, ?, ?)",
        (nome, email, telefone),
    )
    conexao.commit()
    conexao.close()
    messagebox.showinfo("Sucesso", "Cliente salvo com sucesso!")
    limpar_formulario()
  else:
    messagebox.showwarning("Atenção", "Todos os campos devem ser preenchidos!")


def limpar_formulario():
  """Limpa todos os campos do formulário."""
  entry_nome.delete(0, tk.END)
  entry_email.delete(0, tk.END)
  entry_telefone.delete(0, tk.END)
  entry_nome.focus()


def visualizar_clientes():
  """Abre uma nova janela exibindo os clientes numa tabela (Treeview)."""
  janela_visualizacao = tk.Toplevel()
  janela_visualizacao.title("Clientes Cadastrados")
  janela_visualizacao.geometry("500x300")

  tree = ttk.Treeview(
      janela_visualizacao,
      columns=("ID", "Nome", "Email", "Telefone"),
      show="headings",
  )
  tree.heading("ID", text="ID")
  tree.heading("Nome", text="Nome")
  tree.heading("Email", text="Email")
  tree.heading("Telefone", text="Telefone")
  tree.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

  try:
    conexao = sqlite3.connect("clientes.db")
    cursor = conexao.cursor()
    cursor.execute("SELECT * FROM clientes")
    for row in cursor.fetchall():
      tree.insert("", tk.END, values=row)
    conexao.close()
  except Exception as e:
    messagebox.showerror("Erro", f"Erro ao carregar dados: {e}")


# Inicializa o banco de dados
inicializar_banco()

# Configuração da Interface Gráfica
root = tk.Tk()
root.title("Cadastro de Clientes")
root.geometry("380x340")
root.resizable(False, False)

tk.Label(root, text="Nome:").grid(row=0, column=0, padx=10, pady=10, sticky="w")
entry_nome = tk.Entry(root, width=30)
entry_nome.grid(row=0, column=1, padx=10, pady=10)

tk.Label(root, text="Email:").grid(row=1, column=0, padx=10, pady=10, sticky="w")
entry_email = tk.Entry(root, width=30)
entry_email.grid(row=1, column=1, padx=10, pady=10)

tk.Label(root, text="Telefone:").grid(
    row=2, column=0, padx=10, pady=10, sticky="w"
)
entry_telefone = tk.Entry(root, width=30)
entry_telefone.grid(row=2, column=1, padx=10, pady=10)

tk.Button(root, text="Salvar", command=salvar_cliente).grid(
    row=3, column=0, columnspan=2, pady=10, sticky="we", padx=20
)
tk.Button(root, text="Limpar", command=limpar_formulario).grid(
    row=4, column=0, columnspan=2, pady=5, sticky="we", padx=20
)
tk.Button(root, text="Visualizar Clientes", command=visualizar_clientes).grid(
    row=5, column=0, columnspan=2, pady=5, sticky="we", padx=20
)

root.mainloop()
