🍞 Cenário: Padaria "Pão Quentinho" Crie um sistema completo para gerenciar produtos de uma padaria. 📋 Variáveis que devem aparecer no código: conn - Conexão com o banco de dados cursor - Cursor para executar comandos SQL opcao - Variável para controle do menu nome, preco, quantidade - Dados do produto id_produto - ID para atualizar/excluir novo_preco - Novo preço do produto nome_busca - Nome para busca produtos - Lista de produtos Implemente um sistema com menu interativo usando match/case para: Cadastrar produtos (nome, preço, quantidade) Listar todos os produtos Buscar produto por nome Atualizar preço Excluir produto Sair do sistema

import sqlite3

# Conectando ao banco de dados (ou criando se não existir)
conn = sqlite3.connect("paes_quentinhos.db")
cursor = conn.cursor()

# Criando tabela de produtos, se não existir
cursor.execute('''
CREATE TABLE IF NOT EXISTS produtos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    preco REAL NOT NULL,
    quantidade INTEGER NOT NULL
)
''')
conn.commit()

def cadastrar_produto():
    nome = input("Nome do produto: ")
    preco = float(input("Preço: R$ "))
    quantidade = int(input("Quantidade: "))
    cursor.execute("INSERT INTO produtos (nome, preco, quantidade) VALUES (?, ?, ?)", (nome, preco, quantidade))
    conn.commit()
    print(f"Produto '{nome}' cadastrado com sucesso!\n")

def listar_produtos():
    cursor.execute("SELECT * FROM produtos")
    produtos = cursor.fetchall()
    if produtos:
        print("\nLista de Produtos:")
        for prod in produtos:
            print(f"ID: {prod[0]} | Nome: {prod[1]} | Preço: R$ {prod[2]:.2f} | Quantidade: {prod[3]}")
    else:
        print("Nenhum produto cadastrado.")
    print()

def buscar_por_nome():
    nome_busca = input("Digite o nome do produto para buscar: ")
    cursor.execute("SELECT * FROM produtos WHERE nome LIKE ?", ('%' + nome_busca + '%',))
    produtos = cursor.fetchall()
    if produtos:
        print("\nProdutos encontrados:")
        for prod in produtos:
            print(f"ID: {prod[0]} | Nome: {prod[1]} | Preço: R$ {prod[2]:.2f} | Quantidade: {prod[3]}")
    else:
        print("Nenhum produto encontrado com esse nome.")
    print()

def atualizar_preco():
    id_produto = int(input("Digite o ID do produto a ser atualizado: "))
    novo_preco = float(input("Digite o novo preço: R$ "))
    cursor.execute("UPDATE produtos SET preco = ? WHERE id = ?", (novo_preco, id_produto))
    conn.commit()
    if cursor.rowcount > 0:
        print("Preço atualizado com sucesso!\n")
    else:
        print("Produto não encontrado.\n")

def excluir_produto():
    id_produto = int(input("Digite o ID do produto a ser excluído: "))
    cursor.execute("DELETE FROM produtos WHERE id = ?", (id_produto,))
    conn.commit()
    if cursor.rowcount > 0:
        print("Produto excluído com sucesso!\n")
    else:
        print("Produto não encontrado.\n")

# Menu interativo
while True:
    print("====== Padaria Pão Quentinho ======")
    print("1 - Cadastrar Produto")
    print("2 - Listar Produtos")
    print("3 - Buscar Produto por Nome")
    print("4 - Atualizar Preço do Produto")
    print("5 - Excluir Produto")
    print("6 - Sair")
    
    opcao = input("Escolha uma opção: ")

    match opcao:
        case "1":
            cadastrar_produto()
        case "2":
            listar_produtos()
        case "3":
            buscar_por_nome()
        case "4":
            atualizar_preco()
        case "5":
            excluir_produto()
        case "6":
            print("Saindo do sistema. Até mais!")
            break
        case _:
            print("Opção inválida. Tente novamente.\n")

# Encerrando conexão
cursor.close()
conn.close()

💇 Cenário: Salão "Bela Vista" Crie um sistema para gerenciar clientes de um salão de beleza. 📋 Variáveis que devem aparecer no código: conn - Conexão com o banco cursor - Cursor SQL opcao_menu - Controle do menu nome, telefone, servico_preferido - Dados do cliente cliente_id - ID do cliente data_agendamento, servico - Dados do agendamento nome_busca - Nome para busca clientes, agendamentos - Listas de dados Implemente um sistema completo com: Cadastro de clientes (nome, telefone, serviço preferido) Agendamento de horários Histórico de serviços Busca por cliente Relatório de clientes frequentes

import sqlite3

# Conexão com o banco de dados
conn = sqlite3.connect("salao_bela_vista.db")
cursor = conn.cursor()

# Criando tabela de clientes
cursor.execute('''
CREATE TABLE IF NOT EXISTS clientes (
    cliente_id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    telefone TEXT NOT NULL,
    servico_preferido TEXT NOT NULL
)
''')

# Criando tabela de agendamentos
cursor.execute('''
CREATE TABLE IF NOT EXISTS agendamentos (
    agendamento_id INTEGER PRIMARY KEY AUTOINCREMENT,
    cliente_id INTEGER NOT NULL,
    data_agendamento TEXT NOT NULL,
    servico TEXT NOT NULL,
    FOREIGN KEY(cliente_id) REFERENCES clientes(cliente_id)
)
''')

conn.commit()

def cadastrar_cliente():
    nome = input("Nome do cliente: ")
    telefone = input("Telefone: ")
    servico_preferido = input("Serviço preferido: ")
    cursor.execute("INSERT INTO clientes (nome, telefone, servico_preferido) VALUES (?, ?, ?)",
                   (nome, telefone, servico_preferido))
    conn.commit()
    print(f"Cliente '{nome}' cadastrado com sucesso.\n")

def agendar_horario():
    cliente_id = int(input("ID do cliente para agendamento: "))
    # Verifica se cliente existe
    cursor.execute("SELECT nome FROM clientes WHERE cliente_id = ?", (cliente_id,))
    cliente = cursor.fetchone()
    if not cliente:
        print("Cliente não encontrado.\n")
        return
    data_agendamento = input("Data do agendamento (DD/MM/AAAA HH:MM): ")
    servico = input("Serviço a ser agendado: ")
    cursor.execute("INSERT INTO agendamentos (cliente_id, data_agendamento, servico) VALUES (?, ?, ?)",
                   (cliente_id, data_agendamento, servico))
    conn.commit()
    print(f"Agendamento para {cliente[0]} realizado em {data_agendamento} para o serviço '{servico}'.\n")

def mostrar_historico_servicos():
    cliente_id = int(input("ID do cliente para ver histórico: "))
    cursor.execute("""
    SELECT a.data_agendamento, a.servico FROM agendamentos a
    WHERE a.cliente_id = ?
    ORDER BY a.data_agendamento DESC
    """, (cliente_id,))
    agendamentos = cursor.fetchall()
    if agendamentos:
        print(f"\nHistórico de serviços do cliente ID {cliente_id}:")
        for ag in agendamentos:
            print(f"Data: {ag[0]} | Serviço: {ag[1]}")
    else:
        print("Nenhum agendamento encontrado para esse cliente.")
    print()

def buscar_cliente():
    nome_busca = input("Digite o nome do cliente para buscar: ")
    cursor.execute("SELECT cliente_id, nome, telefone, servico_preferido FROM clientes WHERE nome LIKE ?", ('%' + nome_busca + '%',))
    clientes = cursor.fetchall()
    if clientes:
        print("\nClientes encontrados:")
        for c in clientes:
            print(f"ID: {c[0]} | Nome: {c[1]} | Telefone: {c[2]} | Serviço preferido: {c[3]}")
    else:
        print("Nenhum cliente encontrado com esse nome.")
    print()

def relatorio_clientes_frequentes():
    cursor.execute('''
    SELECT c.cliente_id, c.nome, COUNT(a.agendamento_id) AS total_agendamentos
    FROM clientes c
    LEFT JOIN agendamentos a ON c.cliente_id = a.cliente_id
    GROUP BY c.cliente_id
    HAVING total_agendamentos > 0
    ORDER BY total_agendamentos DESC
    ''')
    clientes = cursor.fetchall()
    if clientes:
        print("\nRelatório de clientes frequentes:")
        for c in clientes:
            print(f"ID: {c[0]} | Nome: {c[1]} | Total de agendamentos: {c[2]}")
    else:
        print("Nenhum cliente com agendamentos encontrados.")
    print()

# Menu interativo
while True:
    print("====== Salão Bela Vista ======")
    print("1 - Cadastrar Cliente")
    print("2 - Agendar Horário")
    print("3 - Histórico de Serviços")
    print("4 - Buscar Cliente")
    print("5 - Relatório de Clientes Frequentes")
    print("6 - Sair")
    opcao_menu = input("Escolha uma opção: ")

    match opcao_menu:
        case "1":
            cadastrar_cliente()
        case "2":
            agendar_horario()
        case "3":
            mostrar_historico_servicos()
        case "4":
            buscar_cliente()
        case "5":
            relatorio_clientes_frequentes()
        case "6":
            print("Saindo do sistema. Até logo!")
            break
        case _:
            print("Opção inválida. Tente novamente.\n")

# Fechando conexão
cursor.close()
conn.close()

Desenvolva um sistema para gerenciar pacientes animais. 📋 Variáveis que devem aparecer no código: conexao - Conexão com banco cursor_bd - Cursor SQL opcao_selecionada - Controle do menu nome, especie, raca, idade - Dados do animal nome_dono, telefone - Dados do dono animal_id - ID do animal data_consulta, diagnostico, tratamento - Dados da consulta animais, consultas - Listas de dados Crie um sistema completo para: Cadastrar animais (nome, espécie, raça, idade, dono) Registrar consultas Controle de vacinas Histórico médico Buscar por dono

import sqlite3

# Conexão com banco de dados
conexao = sqlite3.connect("amigo_animal.db")
cursor_bd = conexao.cursor()

# Criar tabela de animais
cursor_bd.execute('''
CREATE TABLE IF NOT EXISTS animais (
    animal_id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    especie TEXT NOT NULL,
    raca TEXT NOT NULL,
    idade INTEGER NOT NULL,
    nome_dono TEXT NOT NULL,
    telefone TEXT NOT NULL
)
''')

# Criar tabela de consultas
cursor_bd.execute('''
CREATE TABLE IF NOT EXISTS consultas (
    consulta_id INTEGER PRIMARY KEY AUTOINCREMENT,
    animal_id INTEGER NOT NULL,
    data_consulta TEXT NOT NULL,
    diagnostico TEXT NOT NULL,
    tratamento TEXT NOT NULL,
    FOREIGN KEY(animal_id) REFERENCES animais(animal_id)
)
''')

# Criar tabela de vacinas
cursor_bd.execute('''
CREATE TABLE IF NOT EXISTS vacinas (
    vacina_id INTEGER PRIMARY KEY AUTOINCREMENT,
    animal_id INTEGER NOT NULL,
    nome_vacina TEXT NOT NULL,
    data_aplicacao TEXT NOT NULL,
    FOREIGN KEY(animal_id) REFERENCES animais(animal_id)
)
''')

conexao.commit()

def cadastrar_animal():
    nome = input("Nome do animal: ")
    especie = input("Espécie: ")
    raca = input("Raça: ")
    idade = int(input("Idade (anos): "))
    nome_dono = input("Nome do dono: ")
    telefone = input("Telefone do dono: ")
    cursor_bd.execute('''
    INSERT INTO animais (nome, especie, raca, idade, nome_dono, telefone)
    VALUES (?, ?, ?, ?, ?, ?)
    ''', (nome, especie, raca, idade, nome_dono, telefone))
    conexao.commit()
    print(f"Animal '{nome}' cadastrado com sucesso.\n")

def registrar_consulta():
    animal_id = int(input("ID do animal para registrar consulta: "))
    cursor_bd.execute("SELECT nome FROM animais WHERE animal_id = ?", (animal_id,))
    animal = cursor_bd.fetchone()
    if not animal:
        print("Animal não encontrado.\n")
        return
    data_consulta = input("Data da consulta (DD/MM/AAAA): ")
    diagnostico = input("Diagnóstico: ")
    tratamento = input("Tratamento: ")
    cursor_bd.execute('''
    INSERT INTO consultas (animal_id, data_consulta, diagnostico, tratamento)
    VALUES (?, ?, ?, ?)
    ''', (animal_id, data_consulta, diagnostico, tratamento))
    conexao.commit()
    print(f"Consulta registrada para o animal '{animal[0]}'.\n")

def controle_vacinas():
    animal_id = int(input("ID do animal para controle de vacinas: "))
    cursor_bd.execute("SELECT nome FROM animais WHERE animal_id = ?", (animal_id,))
    animal = cursor_bd.fetchone()
    if not animal:
        print("Animal não encontrado.\n")
        return
    print(f"Controle de vacinas para '{animal[0]}':")
    cursor_bd.execute("SELECT nome_vacina, data_aplicacao FROM vacinas WHERE animal_id = ?", (animal_id,))
    vacinas = cursor_bd.fetchall()
    if vacinas:
        for v in vacinas:
            print(f"Vacina: {v[0]} | Data de aplicação: {v[1]}")
    else:
        print("Nenhuma vacina registrada.")
    
    opc = input("Deseja registrar uma nova vacina? (s/n): ").lower()
    if opc == 's':
        nome_vacina = input("Nome da vacina: ")
        data_aplicacao = input("Data de aplicação (DD/MM/AAAA): ")
        cursor_bd.execute('''
        INSERT INTO vacinas (animal_id, nome_vacina, data_aplicacao)
        VALUES (?, ?, ?)
        ''', (animal_id, nome_vacina, data_aplicacao))
        conexao.commit()
        print("Vacina registrada com sucesso.\n")
    else:
        print()

def historico_medico():
    animal_id = int(input("ID do animal para ver histórico médico: "))
    cursor_bd.execute("SELECT nome FROM animais WHERE animal_id = ?", (animal_id,))
    animal = cursor_bd.fetchone()
    if not animal:
        print("Animal não encontrado.\n")
        return
    cursor_bd.execute('''
    SELECT data_consulta, diagnostico, tratamento
    FROM consultas WHERE animal_id = ?
    ORDER BY data_consulta DESC
    ''', (animal_id,))
    consultas = cursor_bd.fetchall()
    if consultas:
        print(f"\nHistórico médico do animal '{animal[0]}':")
        for c in consultas:
            print(f"Data: {c[0]} | Diagnóstico: {c[1]} | Tratamento: {c[2]}")
    else:
        print("Nenhuma consulta registrada para esse animal.")
    print()

def buscar_por_dono():
    nome_busca = input("Digite o nome do dono para buscar animais: ")
    cursor_bd.execute('''
    SELECT animal_id, nome, especie, raca, idade FROM animais
    WHERE nome_dono LIKE ?
    ''', ('%' + nome_busca + '%',))
    animais = cursor_bd.fetchall()
    if animais:
        print(f"\nAnimais do dono '{nome_busca}':")
        for a in animais:
            print(f"ID: {a[0]} | Nome: {a[1]} | Espécie: {a[2]} | Raça: {a[3]} | Idade: {a[4]} anos")
    else:
        print("Nenhum animal encontrado para esse dono.")
    print()

# Menu interativo
while True:
    print("====== Clínica Amigo Animal ======")
    print("1 - Cadastrar Animal")
    print("2 - Registrar Consulta")
    print("3 - Controle de Vacinas")
    print("4 - Histórico Médico")
    print("5 - Buscar por Dono")
    print("6 - Sair")
    opcao_selecionada = input("Escolha uma opção: ")

    match opcao_selecionada:
        case "1":
            cadastrar_animal()
        case "2":
            registrar_consulta()
        case "3":
            controle_vacinas()
        case "4":
            historico_medico()
        case "5":
            buscar_por_dono()
        case "6":
            print("Saindo do sistema. Até logo!")
            break
        case _:
            print("Opção inválida. Tente novamente.\n")

# Encerrando conexão
cursor_bd.close()
conexao.close()

📚 Cenário: Biblioteca Municipal Crie um sistema para gerenciar empréstimos de livros. 📋 Variáveis que devem aparecer no código: conn_biblioteca - Conexão com banco cursor_livros - Cursor SQL opcao_menu - Controle do menu titulo, autor, ano_publicacao - Dados do livro nome, email - Dados do usuário livro_id, usuario_id - IDs para empréstimo data_emprestimo, data_devolucao - Datas emprestimo_id - ID do empréstimo livros, usuarios, emprestimos - Listas

import sqlite3
from datetime import datetime, timedelta

def inicializar_biblioteca():
    conn_biblioteca = sqlite3.connect('biblioteca.db')
    cursor_livros = conn_biblioteca.cursor()
    
    cursor_livros.execute('''CREATE TABLE IF NOT EXISTS livros
                           (id INTEGER PRIMARY KEY AUTOINCREMENT,
                            titulo TEXT NOT NULL,
                            autor TEXT NOT NULL,
                            ano_publicacao INTEGER,
                            disponivel INTEGER DEFAULT 1)''')
    
    cursor_livros.execute('''CREATE TABLE IF NOT EXISTS usuarios
                           (id INTEGER PRIMARY KEY AUTOINCREMENT,
                            nome TEXT NOT NULL,
                            email TEXT UNIQUE)''')
    
    cursor_livros.execute('''CREATE TABLE IF NOT EXISTS emprestimos
                           (id INTEGER PRIMARY KEY AUTOINCREMENT,
                            livro_id INTEGER,
                            usuario_id INTEGER,
                            data_emprestimo TEXT,
                            data_devolucao TEXT,
                            FOREIGN KEY(livro_id) REFERENCES livros(id),
                            FOREIGN KEY(usuario_id) REFERENCES usuarios(id))''')
    
    conn_biblioteca.commit()
    return conn_biblioteca, cursor_livros

def menu_biblioteca():
    print("\n📚 BIBLIOTECA MUNICIPAL 📚")
    print("1. Cadastrar Livro")
    print("2. Listar Livros")
    print("3. Cadastrar Usuário")
    print("4. Realizar Empréstimo")
    print("5. Devolver Livro")
    print("6. Ver Livros Emprestados")
    print("7. Sair")
    
    opcao_menu = input("Escolha uma opção: ")
    return opcao_menu

def cadastrar_livro(cursor_livros, conn_biblioteca):
    titulo = input("Título do livro: ")
    autor = input("Autor: ")
    ano = int(input("Ano de publicação: "))
    
    cursor_livros.execute('''INSERT INTO livros (titulo, autor, ano_publicacao)
                          VALUES (?, ?, ?)''', (titulo, autor, ano))
    conn_biblioteca.commit()
    print("Livro cadastrado com sucesso! ✅")

def listar_livros(cursor_livros):
    cursor_livros.execute("SELECT * FROM livros")
    livros = cursor_livros.fetchall()
    
    print("\n=== CATÁLOGO DE LIVROS ===")
    if not livros:
        print("Nenhum livro cadastrado.")
    else:
        for livro in livros:
            status = "Disponível" if livro[4] == 1 else "Emprestado"
            print(f"ID: {livro[0]} | Título: {livro[1]} | Autor: {livro[2]} | Ano: {livro[3]} | Status: {status}")

def cadastrar_usuario(cursor_livros, conn_biblioteca):
    nome = input("Nome do usuário: ")
    email = input("Email: ")
    
    try:
        cursor_livros.execute("INSERT INTO usuarios (nome, email) VALUES (?, ?)", (nome, email))
        conn_biblioteca.commit()
        print("Usuário cadastrado com sucesso! 👤")
    except sqlite3.IntegrityError:
        print("Erro: Email já cadastrado!")

def realizar_emprestimo(cursor_livros, conn_biblioteca):
    listar_livros(cursor_livros)
    try:
        livro_id = int(input("\nID do livro: "))
        usuario_id = int(input("ID do usuário: "))
        data_emprestimo = datetime.now().strftime("%d/%m/%Y")
        data_devolucao = (datetime.now() + timedelta(days=14)).strftime("%d/%m/%Y")
        
        # Verificar se o livro está disponível
        cursor_livros.execute("SELECT disponivel FROM livros WHERE id = ?", (livro_id,))
        livro = cursor_livros.fetchone()
        
        if livro and livro[0] == 1:
            cursor_livros.execute("UPDATE livros SET disponivel = 0 WHERE id = ?", (livro_id,))
            cursor_livros.execute('''INSERT INTO emprestimos (livro_id, usuario_id, data_emprestimo, data_devolucao)
                                  VALUES (?, ?, ?, ?)''', (livro_id, usuario_id, data_emprestimo, data_devolucao))
            conn_biblioteca.commit()
            print(f"Empréstimo realizado com sucesso! Devolução até: {data_devolucao} 📖")
        else:
            print("Livro não disponível para empréstimo!")
    except ValueError:
        print("Erro: IDs devem ser números.")

def devolver_livro(cursor_livros, conn_biblioteca):
    try:
        emprestimo_id = int(input("ID do empréstimo: "))
        
        cursor_livros.execute("SELECT livro_id FROM emprestimos WHERE id = ?", (emprestimo_id,))
        resultado = cursor_livros.fetchone()
        
        if resultado:
            livro_id = resultado[0]
            cursor_livros.execute("UPDATE livros SET disponivel = 1 WHERE id = ?", (livro_id,))
            cursor_livros.execute("DELETE FROM emprestimos WHERE id = ?", (emprestimo_id,))
            conn_biblioteca.commit()
            print("Livro devolvido com sucesso! ✅")
        else:
            print("Empréstimo não encontrado.")
    except ValueError:
        print("Erro: ID deve ser um número.")

def ver_livros_emprestados(cursor_livros):
    cursor_livros.execute('''SELECT e.id, l.titulo, u.nome, e.data_emprestimo, e.data_devolucao 
                             FROM emprestimos e
                             JOIN livros l ON e.livro_id = l.id
                             JOIN usuarios u ON e.usuario_id = u.id''')
    
    emprestimos = cursor_livros.fetchall()
    
    print("\n=== LIVROS EMPRESTADOS ===")
    if not emprestimos:
        print("Nenhum livro emprestado no momento.")
    else:
        for emprestimo in emprestimos:
            print(f"ID Empréstimo: {emprestimo[0]} | Livro: {emprestimo[1]} | Usuário: {emprestimo[2]}")
            print(f"   Data Empréstimo: {emprestimo[3]} | Data Devolução: {emprestimo[4]}\n")

def main():
    conn_biblioteca, cursor_livros = inicializar_biblioteca()
    
    while True:
        opcao_menu = menu_biblioteca()
        
        match opcao_menu:
            case "1":
                cadastrar_livro(cursor_livros, conn_biblioteca)
            case "2":
                listar_livros(cursor_livros)
            case "3":
                cadastrar_usuario(cursor_livros, conn_biblioteca)
            case "4":
                realizar_emprestimo(cursor_livros, conn_biblioteca)
            case "5":
                devolver_livro(cursor_livros, conn_biblioteca)
            case "6":
                ver_livros_emprestados(cursor_livros)
            case "7":
                print("Obrigado por usar o sistema da biblioteca! 👋")
                break
            case _:
                print("Opção inválida! ❌")
    
    conn_biblioteca.close()

if __name__ == "__main__":
    main()
