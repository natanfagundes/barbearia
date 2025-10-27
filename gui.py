# gui.py
import customtkinter as ctk
from services import *
from datetime import datetime
from tkinter import messagebox

ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

class BarbeariaApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Sistema de Barbearia")
        self.geometry("600x500")
        
        # Tabs
        self.tabs = ctk.CTkTabview(self)
        self.tabs.pack(expand=True, fill="both")
        self.tabs.add("Clientes")
        self.tabs.add("Barbeiros")
        self.tabs.add("Agendamentos")
        
        self.clientes_tab()
        self.barbeiros_tab()
        self.agendamentos_tab()
    
    def clientes_tab(self):
        tab = self.tabs.tab("Clientes")
        self.cliente_nome = ctk.CTkEntry(tab, placeholder_text="Nome")
        self.cliente_nome.pack(pady=5)
        self.cliente_tel = ctk.CTkEntry(tab, placeholder_text="Telefone")
        self.cliente_tel.pack(pady=5)
        ctk.CTkButton(tab, text="Adicionar Cliente", command=self.add_cliente_gui).pack(pady=5)
        self.clientes_list = ctk.CTkTextbox(tab, height=200)
        self.clientes_list.pack(pady=5)
        self.update_clientes_list()
    
    def barbeiros_tab(self):
        tab = self.tabs.tab("Barbeiros")
        self.barbeiro_nome = ctk.CTkEntry(tab, placeholder_text="Nome do Barbeiro")
        self.barbeiro_nome.pack(pady=5)
        ctk.CTkButton(tab, text="Adicionar Barbeiro", command=self.add_barbeiro_gui).pack(pady=5)
        self.barbeiros_list = ctk.CTkTextbox(tab, height=200)
        self.barbeiros_list.pack(pady=5)
        self.update_barbeiros_list()
    
    def agendamentos_tab(self):
        tab = self.tabs.tab("Agendamentos")
        self.cliente_id_entry = ctk.CTkEntry(tab, placeholder_text="ID do Cliente")
        self.cliente_id_entry.pack(pady=5)
        self.barbeiro_id_entry = ctk.CTkEntry(tab, placeholder_text="ID do Barbeiro")
        self.barbeiro_id_entry.pack(pady=5)
        self.horario_entry = ctk.CTkEntry(tab, placeholder_text="Horário (AAAA-MM-DD HH:MM)")
        self.horario_entry.pack(pady=5)
        ctk.CTkButton(tab, text="Agendar", command=self.agendar_gui).pack(pady=5)
        self.agendamentos_list = ctk.CTkTextbox(tab, height=200)
        self.agendamentos_list.pack(pady=5)
        self.update_agendamentos_list()
    
    def add_cliente_gui(self):
        add_cliente(self.cliente_nome.get(), self.cliente_tel.get())
        messagebox.showinfo("Sucesso", "Cliente adicionado!")
        self.update_clientes_list()
    
    def add_barbeiro_gui(self):
        add_barbeiro(self.barbeiro_nome.get())
        messagebox.showinfo("Sucesso", "Barbeiro adicionado!")
        self.update_barbeiros_list()
    
    def agendar_gui(self):
        cliente_id = int(self.cliente_id_entry.get())
        barbeiro_id = int(self.barbeiro_id_entry.get())
        horario = self.horario_entry.get()
        if agendar(cliente_id, barbeiro_id, horario):
            messagebox.showinfo("Sucesso", "Agendamento confirmado!")
            self.update_agendamentos_list()
        else:
            messagebox.showerror("Erro", "Horário indisponível!")
    
    def update_clientes_list(self):
        self.clientes_list.delete("0.0", "end")
        for c in listar_clientes():
            self.clientes_list.insert("end", f"ID:{c[0]} - {c[1]} | {c[2]}\n")
    
    def update_barbeiros_list(self):
        self.barbeiros_list.delete("0.0", "end")
        for b in listar_barbeiros():
            self.barbeiros_list.insert("end", f"ID:{b[0]} - {b[1]}\n")
    
    def update_agendamentos_list(self):
        self.agendamentos_list.delete("0.0", "end")
        for a in listar_agendamentos():
            self.agendamentos_list.insert("end", f"ID:{a[0]} - Cliente:{a[1]} | Barbeiro:{a[2]} | {a[3]}\n")
