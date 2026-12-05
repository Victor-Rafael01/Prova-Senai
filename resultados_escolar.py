import customtkinter as ctk
from tkinter import messagebox

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

def calcular():
    nome = entrada_nome.get().strip()
    if not nome:
        messagebox.showwarning("Aviso", "Digite o nome do aluno.")
        return

    try:
        n1 = float(entrada_n1.get().replace(",", "."))
        n2 = float(entrada_n2.get().replace(",", "."))

        if not (0 <= n1 <= 10 and 0 <= n2 <= 10):
            messagebox.showerror("Erro", "Preencha as notas com números de 0 a 10.")
            return

        media = (n1 + n2) / 2

        if media < 5.0:
            situacao = "REPROVADO"
            cor = "#e05252"
        elif media < 7.0:
            situacao = "RECUPERAÇÃO"
            cor = "#e5a93c"
        else:
            situacao = "APROVADO"
            cor = "#4caf70"

        lbl_aluno.configure(text=f"Aluno: {nome}")
        lbl_media.configure(text=f"Média: {media:.1f}".replace(".", ","), text_color=cor)
        lbl_situacao.configure(text=f"Situação: {situacao}", text_color=cor)

    except ValueError:
        messagebox.showerror("Erro", "Preencha as notas com números válidos.")

janela = ctk.CTk()
janela.title("Notas do Aluno")
janela.geometry("360x390")
janela.resizable(False, False)

frame_form = ctk.CTkFrame(janela, fg_color="transparent")
frame_form.pack(fill="x", padx=24, pady=(20, 10))

ctk.CTkLabel(frame_form, text="Nome do Aluno", font=("Roboto", 13)).pack(anchor="w")
entrada_nome = ctk.CTkEntry(frame_form, height=34)
entrada_nome.pack(fill="x", pady=(4, 14))

frame_notas = ctk.CTkFrame(frame_form, fg_color="transparent")
frame_notas.pack(fill="x")
frame_notas.columnconfigure((0, 1), weight=1)

ctk.CTkLabel(frame_notas, text="Nota 1", font=("Roboto", 13)).grid(row=0, column=0, sticky="w")
entrada_n1 = ctk.CTkEntry(frame_notas, height=34)
entrada_n1.grid(row=1, column=0, sticky="ew", padx=(0, 8), pady=(4, 0))

ctk.CTkLabel(frame_notas, text="Nota 2", font=("Roboto", 13)).grid(row=0, column=1, sticky="w", padx=(8, 0))
entrada_n2 = ctk.CTkEntry(frame_notas, height=34)
entrada_n2.grid(row=1, column=1, sticky="ew", padx=(8, 0), pady=(4, 0))

btn_calcular = ctk.CTkButton(
    janela,
    text="CALCULAR RESULTADO",
    font=("Roboto", 13, "bold"),
    height=38,
    command=calcular
)
btn_calcular.pack(fill="x", padx=24, pady=18)

frame_res = ctk.CTkFrame(janela, corner_radius=8)
frame_res.pack(fill="both", expand=True, padx=24, pady=(0, 22))

lbl_aluno = ctk.CTkLabel(frame_res, text="Aluno: -", font=("Roboto", 13), text_color="#aaaaaa")
lbl_aluno.pack(anchor="w", padx=16, pady=(12, 4))

lbl_media = ctk.CTkLabel(frame_res, text="Média: -", font=("Roboto", 18, "bold"))
lbl_media.pack(anchor="w", padx=16, pady=2)

lbl_situacao = ctk.CTkLabel(frame_res, text="Situação: -", font=("Roboto", 15, "bold"))
lbl_situacao.pack(anchor="w", padx=16, pady=(2, 12))

janela.mainloop()