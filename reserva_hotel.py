import customtkinter as ctk
from tkinter import messagebox

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("green")

def moeda(valor):
    return f"R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

def calcular():
    nome = entrada_nome.get().strip()
    if not nome:
        messagebox.showwarning("Aviso", "Informe o nome do hóspede.")
        return

    try:
        diarias = int(entrada_diarias.get())
        valor_diaria = float(entrada_valor.get().replace(",", "."))

        if diarias <= 0 or valor_diaria < 0:
            messagebox.showwarning("Aviso", "Digite valores válidos maiores que zero.")
            return

        subtotal = diarias * valor_diaria
        desconto = subtotal * 0.10 if diarias >= 5 else 0.0
        total = subtotal - desconto

        lbl_hospede.configure(text=f"Hóspede: {nome}")
        lbl_hospedagem.configure(text=moeda(subtotal))
        lbl_desconto.configure(text=moeda(desconto))
        lbl_total.configure(text=moeda(total))

    except ValueError:
        messagebox.showerror("Erro", "Verifique os números digitados.")

janela = ctk.CTk()
janela.title("Controle de Reserva")
janela.geometry("380x420")
janela.resizable(False, False)

form = ctk.CTkFrame(janela, fg_color="transparent")
form.pack(fill="x", padx=24, pady=(20, 10))

ctk.CTkLabel(form, text="Nome do Hóspede", font=("Roboto", 13)).pack(anchor="w")
entrada_nome = ctk.CTkEntry(form, height=34)
entrada_nome.pack(fill="x", pady=(4, 14))

linha_inputs = ctk.CTkFrame(form, fg_color="transparent")
linha_inputs.pack(fill="x")
linha_inputs.columnconfigure((0, 1), weight=1)

ctk.CTkLabel(linha_inputs, text="Qtd. de Diárias", font=("Roboto", 13)).grid(row=0, column=0, sticky="w")
entrada_diarias = ctk.CTkEntry(linha_inputs, height=34)
entrada_diarias.grid(row=1, column=0, sticky="ew", padx=(0, 8), pady=(4, 0))

ctk.CTkLabel(linha_inputs, text="Valor da Diária (R$)", font=("Roboto", 13)).grid(row=0, column=1, sticky="w", padx=(8, 0))
entrada_valor = ctk.CTkEntry(linha_inputs, height=34)
entrada_valor.grid(row=1, column=1, sticky="ew", padx=(8, 0), pady=(4, 0))

btn_calcular = ctk.CTkButton(
    janela,
    text="CALCULAR HOSPEDAGEM",
    font=("Roboto", 13, "bold"),
    height=38,
    command=calcular
)
btn_calcular.pack(fill="x", padx=24, pady=18)

painel = ctk.CTkFrame(janela, corner_radius=8)
painel.pack(fill="both", expand=True, padx=24, pady=(0, 22))
painel.columnconfigure(1, weight=1)

lbl_hospede = ctk.CTkLabel(painel, text="Hóspede: -", font=("Roboto", 13), text_color="#aaaaaa")
lbl_hospede.grid(row=0, column=0, columnspan=2, sticky="w", padx=16, pady=(12, 8))

ctk.CTkLabel(painel, text="Hospedagem:", font=("Roboto", 13)).grid(row=1, column=0, sticky="w", padx=16, pady=2)
lbl_hospedagem = ctk.CTkLabel(painel, text="R$ 0,00", font=("Roboto", 13, "bold"))
lbl_hospedagem.grid(row=1, column=1, sticky="e", padx=16, pady=2)

ctk.CTkLabel(painel, text="Desconto:", font=("Roboto", 13)).grid(row=2, column=0, sticky="w", padx=16, pady=2)
lbl_desconto = ctk.CTkLabel(painel, text="R$ 0,00", font=("Roboto", 13, "bold"))
lbl_desconto.grid(row=2, column=1, sticky="e", padx=16, pady=2)

ctk.CTkLabel(painel, text="Total a Pagar:", font=("Roboto", 15, "bold")).grid(row=3, column=0, sticky="w", padx=16, pady=(10, 12))
lbl_total = ctk.CTkLabel(painel, text="R$ 0,00", font=("Roboto", 17, "bold"), text_color="#4caf70")
lbl_total.grid(row=3, column=1, sticky="e", padx=16, pady=(10, 12))

janela.mainloop()