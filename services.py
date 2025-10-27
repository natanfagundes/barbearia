# services.py
from database import conn, cursor
from datetime import datetime

def add_cliente(nome, telefone):
    cursor.execute("INSERT INTO clientes (nome, telefone) VALUES (?, ?)", (nome, telefone))
    conn.commit()
    print(f"Cliente {nome} adicionado com sucesso!")

def add_barbeiro(nome):
    cursor.execute("INSERT INTO barbeiros (nome) VALUES (?)", (nome,))
    conn.commit()
    print(f"Barbeiro {nome} adicionado com sucesso!")

def listar_clientes():
    cursor.execute("SELECT * FROM clientes")
    return cursor.fetchall()

def listar_barbeiros():
    cursor.execute("SELECT * FROM barbeiros")
    return cursor.fetchall()

def listar_agendamentos():
    cursor.execute("""
        SELECT a.id, c.nome, b.nome, a.horario
        FROM agendamentos a
        JOIN clientes c ON a.cliente_id = c.id
        JOIN barbeiros b ON a.barbeiro_id = b.id
    """)
    return cursor.fetchall()

def agendar(cliente_id, barbeiro_id, horario_str):
    # Verifica conflito
    cursor.execute("SELECT * FROM agendamentos WHERE barbeiro_id = ? AND horario = ?", (barbeiro_id, horario_str))
    if cursor.fetchone():
        print("Horário indisponível!")
        return False
    cursor.execute("INSERT INTO agendamentos (cliente_id, barbeiro_id, horario) VALUES (?, ?, ?)",
                   (cliente_id, barbeiro_id, horario_str))
    conn.commit()
    print("Agendamento confirmado!")
    return True

def cancelar(agendamento_id):
    cursor.execute("DELETE FROM agendamentos WHERE id = ?", (agendamento_id,))
    conn.commit()
    print("Agendamento cancelado!")
