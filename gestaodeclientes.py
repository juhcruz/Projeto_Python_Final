import csv
import os
from tkinter import *
from tkinter.ttk import *
from tkinter.messagebox import *
from tkinter import filedialog
from ligacao import conectar

COR_FUNDO = "#F4F8FD"
COR_CARD = "#FFFFFF"
COR_BORDA = "#E2EBF6"
COR_TEXTO = "#0F172A"
COR_SUBTEXTO = "#64748B"
COR_AZUL = "#007BFF"
COR_AZUL_HOVER = "#0062CC"
COR_LINHA_ALT = "#F8FAFC"
COR_SELECAO = "#E0F0FF"

CSV_PADRAO = "clientes.csv"


def mostrar_da_bd():
    con = conectar()
    if not con:
        showerror("Erro", "Não foi possível ligar à BD")
        return

    cursor = con.cursor()
    sql = "select id, nome, morada, localidade, zona, contacto from cliente order by id;"
    cursor.execute(sql)
    info = cursor.fetchall()
    con.close()

    limpar()
    for idx, linha in enumerate(info):
        tag = "par" if idx % 2 == 0 else "impar"
        tree.insert("", END, values=linha, tags=(tag,))


def carregar_dados_bd():
    con = conectar()
    if not con:
        showerror("Erro", "Não foi possível ligar à BD")
        return

    cursor = con.cursor()
    cursor.execute("select count(*) from cliente;")
    total = cursor.fetchone()[0]

    if total == 0:
        caminho = CSV_PADRAO if os.path.exists(CSV_PADRAO) else filedialog.askopenfilename(
            title="Selecionar ficheiro CSV",
            filetypes=[("Ficheiros CSV", "*.csv"), ("Todos os ficheiros", "*.*")],
        )

        if not caminho:
            con.close()
            showerror("Aviso", "Nenhum ficheiro CSV selecionado.")
            return

        with open(caminho, mode="r", encoding="utf-8-sig", newline="") as f:
            leitor = csv.reader(f, delimiter=";")
            for i, linha in enumerate(leitor):
                if not linha or all(c.strip() == "" for c in linha):
                    continue
                if i == 0 and linha[0].strip().lower() == "nome":
                    continue
                if len(linha) >= 5:
                    sql = (
                        "insert into cliente(nome, morada, localidade, zona, contacto) "
                        "values(%s, %s, %s, %s, %s);"
                    )
                    cursor.execute(
                        sql,
                        (
                            linha[0].strip(),
                            linha[1].strip(),
                            linha[2].strip(),
                            linha[3].strip(),
                            linha[4].strip(),
                        ),
                    )
                elif len(linha) == 4:
                    sql = (
                        "insert into cliente(nome, morada, localidade, zona, contacto) "
                        "values(%s, %s, %s, %s, %s);"
                    )
                    cursor.execute(
                        sql,
                        (
                            linha[0].strip(),
                            linha[1].strip(),
                            linha[2].strip(),
                            linha[3].strip(),
                            "",
                        ),
                    )
        con.commit()
        con.close()
        showinfo("Carregar", "Dados carregados do CSV para a BD com sucesso!")
    else:
        con.close()

    mostrar_da_bd()


def limpar():
    linhas = tree.get_children()
    tree.delete(*linhas)


def remover_cliente():
    linha = tree.selection()
    if len(linha) == 0:
        showerror("Erro!", "Tem que selecionar um cliente na listagem")
        return

    if askyesno("Remover?", "Tem a certeza que deseja remover o cliente selecionado?"):
        dados = tree.item(linha[0])["values"]
        cliente_id = dados[0]

        con = conectar()
        if not con:
            showerror("Erro", "Não foi possível ligar à BD")
            return

        cursor = con.cursor()
        sql = "delete from cliente where id = %s;"
        cursor.execute(sql, (cliente_id,))
        con.commit()
        con.close()

        tree.delete(linha[0])
        showinfo("Eliminar", "O cliente selecionado foi removido com sucesso!")


def abrir_gravar():
    f3.pack(pady=(0, 18), padx=28, fill="x")
    linha = tree.selection()

    if len(linha) > 0:
        dados = tree.item(linha[0])["values"]
        eid.configure(state="normal")
        eid.delete(0, END)
        eid.insert(0, dados[0])
        eid.configure(state="readonly")

        enome.delete(0, END)
        enome.insert(0, dados[1])

        emorada.delete(0, END)
        emorada.insert(0, dados[2])

        elocalidade.delete(0, END)
        elocalidade.insert(0, dados[3])

        ezona.delete(0, END)
        ezona.insert(0, dados[4])

        econtacto.delete(0, END)
        econtacto.insert(0, dados[5] if len(dados) > 5 else "")
    else:
        eid.configure(state="normal")
        eid.delete(0, END)
        eid.configure(state="readonly")

        enome.delete(0, END)
        emorada.delete(0, END)
        elocalidade.delete(0, END)
        ezona.delete(0, END)
        econtacto.delete(0, END)


def cancelar():
    f3.pack_forget()


def gravar_dados():
    id_texto = eid.get().strip()
    newnome = enome.get().strip()
    newmorada = emorada.get().strip()
    newlocalidade = elocalidade.get().strip()
    newzona = ezona.get().strip()
    newcontacto = econtacto.get().strip()

    if not newnome:
        showerror("Erro", "O campo Nome é obrigatório.")
        return

    con = conectar()
    if not con:
        showerror("Erro", "Não foi possível ligar à BD")
        return

    cursor = con.cursor()

    if id_texto:
        sql = (
            "update cliente set nome=%s, morada=%s, localidade=%s, zona=%s, contacto=%s "
            "where id=%s;"
        )
        cursor.execute(
            sql,
            (newnome, newmorada, newlocalidade, newzona, newcontacto, int(id_texto)),
        )
        con.commit()
        con.close()
        showinfo("Gravação", "Dados atualizados com sucesso!")
    else:
        sql = (
            "insert into cliente(nome, morada, localidade, zona, contacto) "
            "values(%s, %s, %s, %s, %s);"
        )
        cursor.execute(sql, (newnome, newmorada, newlocalidade, newzona, newcontacto))
        con.commit()
        con.close()
        showinfo("Gravação", "Novo cliente gravado com sucesso!")

    f3.pack_forget()
    mostrar_da_bd()


jan = Tk()
jan.geometry("1040x650")
jan.minsize(880, 540)
jan.title("Gestão de Pacientes - Clínica de Psicologia")
jan.configure(bg=COR_FUNDO)

style = Style(jan)
style.theme_use("clam")

style.configure(".", background=COR_FUNDO, foreground=COR_TEXTO, font=("Segoe UI", 10))
style.configure("TFrame", background=COR_FUNDO)
style.configure("Card.TFrame", background=COR_CARD)
style.configure("Topo.TFrame", background=COR_CARD)

style.configure("TLabel", background=COR_FUNDO, foreground=COR_TEXTO, font=("Segoe UI", 10))
style.configure("CardLabel.TLabel", background=COR_CARD, foreground=COR_TEXTO, font=("Segoe UI", 10))
style.configure("Brand.TLabel", background=COR_CARD, foreground=COR_AZUL, font=("Segoe UI", 13, "bold"))
style.configure("SubBrand.TLabel", background=COR_CARD, foreground=COR_SUBTEXTO, font=("Segoe UI", 9))
style.configure("Titulo.TLabel", background=COR_FUNDO, foreground=COR_TEXTO, font=("Segoe UI", 16, "bold"))
style.configure("Destaque.TLabel", background=COR_FUNDO, foreground=COR_AZUL, font=("Segoe UI", 16, "bold"))

style.configure(
    "Primario.TButton",
    background=COR_AZUL,
    foreground="#FFFFFF",
    font=("Segoe UI", 10, "bold"),
    padding=(14, 7),
    borderwidth=0,
)
style.map(
    "Primario.TButton",
    background=[("active", COR_AZUL_HOVER), ("pressed", COR_AZUL_HOVER)],
)

style.configure(
    "Secundario.TButton",
    background=COR_CARD,
    foreground=COR_TEXTO,
    font=("Segoe UI", 10),
    padding=(12, 7),
    bordercolor=COR_BORDA,
    lightcolor=COR_CARD,
    darkcolor=COR_CARD,
)
style.map(
    "Secundario.TButton",
    background=[("active", COR_LINHA_ALT), ("pressed", COR_SELECAO)],
)

style.configure(
    "Treeview",
    background=COR_CARD,
    fieldbackground=COR_CARD,
    foreground=COR_TEXTO,
    rowheight=28,
    borderwidth=0,
    font=("Segoe UI", 10),
)
style.configure(
    "Treeview.Heading",
    background=COR_LINHA_ALT,
    foreground=COR_TEXTO,
    font=("Segoe UI", 10, "bold"),
    padding=(8, 8),
    relief="flat",
)
style.map(
    "Treeview.Heading",
    background=[("active", COR_SELECAO)],
)
style.map(
    "Treeview",
    background=[("selected", COR_SELECAO)],
    foreground=[("selected", COR_AZUL)],
)

topo = Frame(jan, style="Topo.TFrame", padding=(28, 12))
topo.pack(fill="x")

cabecalho = Frame(jan)
cabecalho.pack(fill="x", padx=28, pady=(16, 6))
Label(cabecalho, text="Gestão de Pacientes", style="Titulo.TLabel").pack(side="left")
Label(cabecalho, text=" mais simples. mais inteligente.", style="Destaque.TLabel").pack(side="left")

f1 = Frame(jan, style="Card.TFrame", padding=12)
f1.pack(pady=(6, 12), padx=28, fill="both", expand=True)

f2 = Frame(jan)
f2.pack(pady=(0, 12), padx=28)

f3 = Frame(jan, style="Card.TFrame", padding=16)

tree = Treeview(
    f1,
    columns=("id", "nome", "morada", "localidade", "zona", "contacto"),
    show="headings",
    height=10,
)
tree.grid(row=0, column=0, sticky="nsew")

tree.tag_configure("par", background=COR_CARD)
tree.tag_configure("impar", background=COR_LINHA_ALT)

tree.heading("id", text="ID")
tree.heading("nome", text="Nome")
tree.heading("morada", text="Morada")
tree.heading("localidade", text="Localidade")
tree.heading("zona", text="Zona")
tree.heading("contacto", text="Contacto")

tree.column("id", width=60, anchor="center")
tree.column("nome", width=185)
tree.column("morada", width=220)
tree.column("localidade", width=140)
tree.column("zona", width=115)
tree.column("contacto", width=130, anchor="center")

scroll = Scrollbar(f1, orient="vertical", command=tree.yview)
tree.configure(yscrollcommand=scroll.set)
scroll.grid(row=0, column=1, sticky="ns")

f1.columnconfigure(0, weight=1)
f1.rowconfigure(0, weight=1)

bcarregar = Button(f2, text="Carregar", style="Primario.TButton", command=carregar_dados_bd)
bcarregar.grid(row=0, column=0, padx=6)

blimpar = Button(f2, text="Limpar", style="Secundario.TButton", command=limpar)
blimpar.grid(row=0, column=1, padx=6)

bremover = Button(f2, text="Remover", style="Secundario.TButton", command=remover_cliente)
bremover.grid(row=0, column=2, padx=6)

bgravar_abrir = Button(f2, text="Adicionar Cliente", style="Primario.TButton", command=abrir_gravar)
bgravar_abrir.grid(row=0, column=3, padx=6)

bsair = Button(f2, text="Sair", style="Secundario.TButton", command=jan.destroy)
bsair.grid(row=0, column=4, padx=6)

lid = Label(f3, text="ID:", style="CardLabel.TLabel")
lnome = Label(f3, text="Nome:", style="CardLabel.TLabel")
lmorada = Label(f3, text="Morada:", style="CardLabel.TLabel")
llocalidade = Label(f3, text="Localidade:", style="CardLabel.TLabel")
lzona = Label(f3, text="Zona:", style="CardLabel.TLabel")
lcontacto = Label(f3, text="Contacto:", style="CardLabel.TLabel")

eid = Entry(f3, state="readonly", width=12)
enome = Entry(f3, width=32)
emorada = Entry(f3, width=32)
elocalidade = Entry(f3, width=32)
ezona = Entry(f3, width=32)
econtacto = Entry(f3, width=32)

bguardar = Button(f3, text="Confirmar Gravação", style="Primario.TButton", command=gravar_dados)
bcancelar = Button(f3, text="Cancelar", style="Secundario.TButton", command=cancelar)

lid.grid(row=0, column=0, padx=6, pady=4, sticky="w")
eid.grid(row=0, column=1, padx=6, pady=4, sticky="w")

lnome.grid(row=1, column=0, padx=6, pady=4, sticky="w")
enome.grid(row=1, column=1, padx=6, pady=4, sticky="w")

lmorada.grid(row=2, column=0, padx=6, pady=4, sticky="w")
emorada.grid(row=2, column=1, padx=6, pady=4, sticky="w")

llocalidade.grid(row=0, column=2, padx=(18, 6), pady=4, sticky="w")
elocalidade.grid(row=0, column=3, padx=6, pady=4, sticky="w")

lzona.grid(row=1, column=2, padx=(18, 6), pady=4, sticky="w")
ezona.grid(row=1, column=3, padx=6, pady=4, sticky="w")

lcontacto.grid(row=2, column=2, padx=(18, 6), pady=4, sticky="w")
econtacto.grid(row=2, column=3, padx=6, pady=4, sticky="w")

bguardar.grid(row=3, column=2, padx=(18, 6), pady=8, sticky="e")
bcancelar.grid(row=3, column=3, padx=6, pady=8, sticky="w")

jan.mainloop()