# models.py
from datetime import datetime

class Cliente:
    def __init__(self, nome, telefone):
        self.nome = nome
        self.telefone = telefone

class Barbeiro:
    def __init__(self, nome):
        self.nome = nome

class Agendamento:
    def __init__(self, cliente_id, barbeiro_id, horario):
        self.cliente_id = cliente_id
        self.barbeiro_id = barbeiro_id
        self.horario = horario  # datetime
