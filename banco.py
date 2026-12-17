import csv
import os
import sqlite3

PASTA = os.path.dirname(os.path.abspath(__file__))
ARQUIVO = os.path.join(PASTA, "gastos.csv")
BANCO = os.path.join(PASTA, "gastos.db")


def criar_banco():
    """Cria o banco e a tabela de gastos, se ainda não existirem."""
    conexao = sqlite3.connect(BANCO)
    conexao.execute("""
        CREATE TABLE IF NOT EXISTS gastos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            data TEXT NOT NULL,
            descricao TEXT NOT NULL,
            valor REAL NOT NULL,
            categoria TEXT NOT NULL
        )
    """)
    conexao.execute("""
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            senha_hash TEXT NOT NULL
        )
    """)
    colunas = [linha[1] for linha in conexao.execute("PRAGMA table_info(gastos)")]
    if "usuario_id" not in colunas:
        conexao.execute("ALTER TABLE gastos ADD COLUMN usuario_id INTEGER REFERENCES usuarios(id)")
    conexao.commit()
    conexao.close()


def migrar_csv():
    """Passa os gastos do CSV antigo para o banco, se o banco ainda estiver vazio."""
    if not os.path.exists(ARQUIVO):
        return
    conexao = sqlite3.connect(BANCO)
    quantidade = conexao.execute("SELECT COUNT(*) FROM gastos").fetchone()[0]
    if quantidade == 0:
        gastos_csv = ler_csv()
        for gasto in gastos_csv:
            conexao.execute(
                "INSERT INTO gastos (data, descricao, valor, categoria) VALUES (?, ?, ?, ?)",
                (gasto["data"], gasto["descricao"], gasto["valor"], gasto["categoria"]),
            )
        conexao.commit()
        print(f"✔ {len(gastos_csv)} gastos copiados do CSV para o banco!")
    conexao.close()


def ler_csv():
    """Lê os gastos do arquivo CSV. Se o arquivo não existir, começa vazio."""
    gastos = []
    if os.path.exists(ARQUIVO):
        with open(ARQUIVO, "r", encoding="utf-8") as arquivo:
            leitor = csv.DictReader(arquivo)
            for linha in leitor:
                linha["valor"] = float(linha["valor"])
                linha.setdefault("data", "sem data")
                gastos.append(linha)
    return gastos


def carregar_gastos(usuario_id=None):
    """Lê todos os gastos do banco, do mais antigo para o mais novo."""
    conexao = sqlite3.connect(BANCO)
    conexao.row_factory = sqlite3.Row
    if usuario_id is None:
        linhas = conexao.execute("SELECT * FROM gastos ORDER BY id").fetchall()
    else:
        linhas = conexao.execute(
            "SELECT * FROM gastos WHERE usuario_id = ? ORDER BY id", (usuario_id,)
        ).fetchall()
    conexao.close()
    return [dict(linha) for linha in linhas]


def buscar_gasto(id_gasto, usuario_id=None):
    """Busca um gasto pelo id. Devolve None se ele não existir."""
    conexao = sqlite3.connect(BANCO)
    conexao.row_factory = sqlite3.Row
    if usuario_id is None:
        linha = conexao.execute("SELECT * FROM gastos WHERE id = ?", (id_gasto,)).fetchone()
    else:
        linha = conexao.execute(
            "SELECT * FROM gastos WHERE id = ? AND usuario_id = ?", (id_gasto, usuario_id)
        ).fetchone()
    conexao.close()
    if linha is None:
        return None
    return dict(linha)


def inserir_gasto(gasto):
    """Grava um gasto novo no banco e devolve o id que ele recebeu."""
    conexao = sqlite3.connect(BANCO)
    cursor = conexao.execute(
    "INSERT INTO gastos (data, descricao, valor, categoria, usuario_id) VALUES (?, ?, ?, ?, ?)",
        (gasto["data"], gasto["descricao"], gasto["valor"], gasto["categoria"], gasto.get("usuario_id")),
    )
    conexao.commit()
    novo_id = cursor.lastrowid
    conexao.close()
    return novo_id


def atualizar_gasto(gasto):
    """Grava no banco as alterações de um gasto que já existe."""
    conexao = sqlite3.connect(BANCO)
    conexao.execute(
        "UPDATE gastos SET data = ?, descricao = ?, valor = ?, categoria = ? WHERE id = ?",
        (gasto["data"], gasto["descricao"], gasto["valor"], gasto["categoria"], gasto["id"]),
    )
    conexao.commit()
    conexao.close()


def excluir_gasto(id_gasto, usuario_id=None):
    """Apaga do banco o gasto com este id."""
    conexao = sqlite3.connect(BANCO)
    if usuario_id is None:
        conexao.execute("DELETE FROM gastos WHERE id = ?", (id_gasto,))
    else:
        conexao.execute("DELETE FROM gastos WHERE id = ? AND usuario_id = ?", (id_gasto, usuario_id))
    conexao.commit()
    conexao.close()

def criar_usuario(nome, email, senha_hash):
    """Cadastra um usuário. Devolve o id dele, ou None se o e-mail já existir."""
    conexao = sqlite3.connect(BANCO)
    try:
        cursor = conexao.execute(
            "INSERT INTO usuarios (nome, email, senha_hash) VALUES (?, ?, ?)",
            (nome, email, senha_hash),
        )
    except sqlite3.IntegrityError:
        conexao.close()
        return None
    novo_id = cursor.lastrowid
    conexao.execute("UPDATE gastos SET usuario_id = ? WHERE usuario_id IS NULL", (novo_id,))
    conexao.commit()
    conexao.close()
    return novo_id


def buscar_usuario_por_email(email):
    """Busca um usuário pelo e-mail. Devolve None se não existir."""
    conexao = sqlite3.connect(BANCO)
    conexao.row_factory = sqlite3.Row
    linha = conexao.execute("SELECT * FROM usuarios WHERE email = ?", (email,)).fetchone()
    conexao.close()
    if linha is None:
        return None
    return dict(linha)
