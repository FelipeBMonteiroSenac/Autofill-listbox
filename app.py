"""
Sistema de busca com autocomplete utilizando CustomTkinter + tkinter.Listbox
- Dados armazenados em tupla (em memória)
- Busca em tempo real com filtragem case-insensitive
- Listbox estilizado para combinar com o tema dark do CustomTkinter
- Totalmente compatível com qualquer versão do customtkinter
"""

import customtkinter as ctk
import tkinter as tk
from typing import List


# ========================================
# CONFIGURAÇÕES GLOBAIS E DADOS
# ========================================

ctk.set_appearance_mode("dark")       # Tema escuro
ctk.set_default_color_theme("blue")   # Cor primária azul

# Dados de exemplo (podem vir de arquivo, banco de dados, API etc.)
DADOS_PESSOAS = (
    "Ana Clara", "Bruno Oliveira", "Carlos Eduardo", "Carla Menezes",
    "Diego Santos", "Eduarda Lima", "Felipe Costa", "Fernanda Alves",
    "Gabriel Silva", "Giovana Pereira", "Henrique Rocha", "Isabela Torres",
    "João Victor", "Julia Fernandes", "Lucas Mendes", "Mariana Duarte",
    "Pedro Henrique", "Rafaela Gomes", "Thiago Martins", "Vitória Souza",
    "Leonardo Batista", "Larissa Ferreira", "Matheus Cardoso", "Natália Ribeiro"
)


class AutocompleteApp(ctk.CTk):
    """Janela principal com funcionalidade de busca com autocomplete."""

    def __init__(self):
        super().__init__()

        # Configuração da janela principal
        self.title("Sistema de Busca com Autocomplete")
        self.geometry("700x650")
        self.resizable(False, False)

        self._criar_interface()
        self._carregar_dados_iniciais()

    def _criar_interface(self):
        """Cria todos os widgets da interface."""
        
        # Título principal
        titulo = ctk.CTkLabel(
            self,
            text="Busca com Autocomplete",
            font=("Segoe UI", 28, "bold")
        )
        titulo.pack(pady=25)

        # Campo de entrada (busca)
        self.entry_busca = ctk.CTkEntry(
            self,
            placeholder_text="Digite para buscar...",
            height=48,
            font=("Segoe UI", 16),
            corner_radius=12
        )
        self.entry_busca.pack(padx=70, fill="x")
        self.entry_busca.bind("<KeyRelease>", self._atualizar_resultados)
        self.entry_busca.focus()

        # Lista de resultados (usando tk.Listbox por máxima compatibilidade)
        self.listbox = tk.Listbox(
            self,
            font=("Segoe UI", 14),
            bg="#2b2b2b",                    # Fundo escuro
            fg="#ffffff",                    # Texto branco
            selectbackground="#1f6aa5",      # Cor de seleção (azul bonito)
            selectforeground="white",
            activestyle="none",              # Remove linha pontilhada
            highlightthickness=0,
            relief="flat",
            bd=0,
            height=3
        )
        self.listbox.pack(padx=70, fill="both", expand=False)
        self.listbox.bind("<<ListboxSelect>>", self._selecionar_item)

        # Label que exibe o item atualmente selecionado
        self.label_resultado = ctk.CTkLabel(
            self,
            text="Nenhum item selecionado",
            font=("Segoe UI", 14),
            text_color="#888888"
        )
        self.label_resultado.pack(pady=12)

    def _carregar_dados_iniciais(self):
        """Exibe todos os itens ao iniciar o aplicativo."""
        self._atualizar_lista(sorted(DADOS_PESSOAS, key=str.lower))

    def _atualizar_resultados(self, event=None):
        """
        Filtra os dados conforme o texto digitado.
        Chamado a cada tecla pressionada no campo de busca.
        """
        termo = self.entry_busca.get().strip().lower()

        if not termo:
            # Sem texto → mostra todos os itens
            resultados = sorted(DADOS_PESSOAS, key=str.lower)
        else:
            # Filtra itens que contêm o texto digitado (case-insensitive)
            resultados = [
                nome for nome in DADOS_PESSOAS
                if termo in nome.lower()
            ]

        self._atualizar_lista(resultados)

    def _atualizar_lista(self, itens: List[str]):
        """
        Atualiza o conteúdo do Listbox com a lista fornecida.
        """
        self.listbox.delete(0, tk.END)

        if not itens:
            self.listbox.insert(tk.END, "Nenhum resultado encontrado")
            return

        for item in itens:
            self.listbox.insert(tk.END, item)

    def _selecionar_item(self, event=None):
        """
        Preenche o campo de busca com o item selecionado na lista
        e atualiza o label de resultado.
        """
        selecao = self.listbox.curselection()
        if not selecao:
            return

        item_selecionado = self.listbox.get(selecao[0])

        if item_selecionado == "Nenhum resultado encontrado":
            return

        # Preenche o campo de busca
        self.entry_busca.delete(0, "end")
        self.entry_busca.insert(0, item_selecionado)

        # Atualiza label de status
        self.label_resultado.configure(
            text=f"Selecionado: {item_selecionado}",
            text_color="#ffffff"
        )


# ========================================
# EXECUÇÃO DO APLICATIVO
# ========================================

if __name__ == "__main__":
    app = AutocompleteApp()
    app.mainloop()