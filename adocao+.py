import datetime
import random

ARQUIVO = "animais.txt"

def gerar_id(animais):

    ids_existentes = {a["id"] for a in animais}
    while True:
        novo_id = str(random.randint(100000, 999999))
        if novo_id not in ids_existentes:
            return novo_id

def salvar_animais(animais):
    with open(ARQUIVO, "w", encoding="utf-8") as f:
        for a in animais:
            f.write(f"ID: {a['id']}\n")
            f.write(f"NOME: {a['nome']}\n")
            f.write(f"ESPÉCIE: {a['especie']}\n")
            f.write(f"RAÇA: {a['raca']}\n")
            f.write(f"IDADE: {a['idade']}\n")
            f.write(f"SAÚDE: {a['saude']}\n")
            f.write(f"DATA_CHEGADA: {a['data_chegada']}\n")
            f.write(f"COMPORTAMENTO: {a['comportamento']}\n")
            f.write("TAREFAS: " + "; ".join(a["tarefas"]) + "\n")
            f.write("---\n")

def carregar_animais():
    animais = []
    try:
        with open(ARQUIVO, "r", encoding="utf-8") as f:
            blocos = f.read().split("---\n")
            for bloco in blocos:
                if bloco.strip() == "":
                    continue
                dados = {}
                tarefas = []
                for linha in bloco.strip().split("\n"):
                    if ":" not in linha:
                        continue
                    chave, valor = linha.split(":", 1)
                    chave = chave.strip().upper()
                    valor = valor.strip()
                    if chave == "ID":
                        dados["id"] = valor
                    elif chave == "NOME":
                        dados["nome"] = valor
                    elif chave == "ESPÉCIE":
                        dados["especie"] = valor
                    elif chave == "RAÇA":
                        dados["raca"] = valor
                    elif chave == "IDADE":
                        dados["idade"] = valor
                    elif chave == "SAÚDE":
                        dados["saude"] = valor
                    elif chave == "DATA_CHEGADA":
                        dados["data_chegada"] = valor
                    elif chave == "COMPORTAMENTO":
                        dados["comportamento"] = valor
                    elif chave == "TAREFAS":
                        tarefas = [t.strip() for t in valor.split(";") if t.strip()]
                dados["tarefas"] = tarefas
                animais.append(dados)
    except FileNotFoundError:
        pass
    return animais

def adicionar_animal():
    animais = carregar_animais()
    id_animal = gerar_id(animais)
    print(f"\nID gerado para o novo animal: {id_animal}\n")

    nome = input("Nome do animal: ")
    especie = input("Espécie: ")
    raca = input("Raça: ")
    idade = input("Idade (em anos): ")
    saude = input("Estado de saúde: ")
    data_chegada = input("Data de chegada (AAAA-MM-DD): ")
    comportamento = input("Comportamento: ")

    animal = {
        "id": id_animal,
        "nome": nome,
        "especie": especie,
        "raca": raca,
        "idade": idade,
        "saude": saude,
        "data_chegada": data_chegada,
        "comportamento": comportamento,
        "tarefas": []
    }

    animais.append(animal)
    salvar_animais(animais)
    print(f"\nAnimal '{nome}' (ID {id_animal}) adicionado com sucesso!\n")

def listar_animais():
    animais = carregar_animais()
    if not animais:
        print("\nNenhum animal cadastrado.\n")
        return

    for a in animais:
        print("=" * 40)
        print(f"ID: {a['id']}")
        print(f"Nome: {a['nome']}")
        print(f"Espécie: {a['especie']}")
        print(f"Raça: {a['raca']}")
        print(f"Idade: {a['idade']}")
        print(f"Saúde: {a['saude']}")
        print(f"Data de chegada: {a['data_chegada']}")
        print(f"Comportamento: {a['comportamento']}")

        if a["tarefas"]:
            print("Tarefas:")
            for t in a["tarefas"]:
                print(f"  - {t}")

                data = extrair_data(t)
                if data:
                    dias = (data - datetime.date.today()).days

                    if dias > 0:
                        print(f"Faltam {dias} dias para essa tarefa.")
                    elif dias == 0:
                        print("A tarefa é HOJE!")
                    else:
                        print(f"A tarefa está atrasada há {-dias} dias.")
        else:
            print("Nenhuma tarefa registrada.")
        print("=" * 40)

def buscar_animal_por_id(animais, id_busca):
    for a in animais:
        if a["id"] == id_busca:
            return a
    return None

def atualizar_animal():
    id_busca = input("Digite o ID do animal a atualizar: ")
    animais = carregar_animais()
    animal = buscar_animal_por_id(animais, id_busca)

    if animal:
        print("\nDeixe em branco para manter o valor atual.\n")
        animal["especie"] = input(f"Nova espécie ({animal['especie']}): ") or animal["especie"]
        animal["raca"] = input(f"Nova raça ({animal['raca']}): ") or animal["raca"]
        animal["idade"] = input(f"Nova idade ({animal['idade']}): ") or animal["idade"]
        animal["saude"] = input(f"Novo estado de saúde ({animal['saude']}): ") or animal["saude"]
        animal["data_chegada"] = input(f"Nova data de chegada ({animal['data_chegada']}): ") or animal["data_chegada"]
        animal["comportamento"] = input(f"Novo comportamento ({animal['comportamento']}): ") or animal["comportamento"]
        salvar_animais(animais)
        print("\nAnimal atualizado com sucesso!\n")
    else:
        print("ID não encontrado.")

def remover_animal():
    id_busca = input("Digite o ID do animal a remover: ")
    animais = carregar_animais()
    novos = [a for a in animais if a["id"] != id_busca]
    if len(novos) == len(animais):
        print("ID não encontrado.")
        return
    salvar_animais(novos)
    print(f"\nAnimal com ID '{id_busca}' removido com sucesso!\n")

def adicionar_tarefa():
    id_busca = input("Digite o ID do animal: ")
    animais = carregar_animais()
    animal = buscar_animal_por_id(animais, id_busca)

    if animal:
        tarefa = input("Descreva a tarefa (ex: Banho em 2025-12-01): ")
        animal["tarefas"].append(tarefa)
        salvar_animais(animais)
        print("\nTarefa adicionada com sucesso!\n")
    else:
        print("ID não encontrado.")

def extrair_data(texto):
    partes = texto.split()
    for p in partes:
        if len(p) == 10 and p[4] == "-" and p[7] == "-":
            ano = p[:4]
            mes = p[5:7]
            dia = p[8:10]

            if ano.isdigit() and mes.isdigit() and dia.isdigit():
                try:
                    return datetime.date(int(ano), int(mes), int(dia))
                except ValueError:
                    return None
    return None

def menu():
    while True:
        print("\n===== SISTEMA DE ADOÇÃO DE ANIMAIS =====")
        print("1. Adicionar animal")
        print("2. Listar animais")
        print("3. Atualizar animal")
        print("4. Remover animal")
        print("5. Adicionar tarefa a um animal")
        print("0. Sair")

        opc = input("Escolha uma opção: ")

        if opc == "1":
            adicionar_animal()
        elif opc == "2":
            listar_animais()
        elif opc == "3":
            atualizar_animal()
        elif opc == "4":
            remover_animal()
        elif opc == "5":
            adicionar_tarefa()
        elif opc == "0":
            print("Encerrando o sistema...")
            break
        else:
            print("Opção inválida!")

menu()