def adicionar_aluno(lista):
    nome = input("Nome do aluno: ")
    nota = float(input(f"Nota de {nome}: "))
    lista.append({"nome": nome, "nota": nota})
    print(f"{nome} adicionado com nota {nota}.\n")

def mostrar_alunos(lista):
    if not lista:
        print("Nenhum aluno cadastrado.\n")
        return
    print("Lista de alunos:")
    for aluno in lista:
        print(f"{aluno['nome']} - {aluno['nota']}")
    print()

def media_turma(lista):
    if not lista:
        print("Nenhum aluno cadastrado.\n")
        return
    media = sum(aluno['nota'] for aluno in lista) / len(lista)
    print(f"A média da turma é: {media:.2f}\n")

alunos = []

while True:
    print("1 - Adicionar aluno")
    print("2 - Mostrar alunos")
    print("3 - Mostrar média da turma")
    print("4 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        adicionar_aluno(alunos)
    elif opcao == "2":
        mostrar_alunos(alunos)
    elif opcao == "3":
        media_turma(alunos)
    elif opcao == "4":
        print("Saindo...")
        break
    else:
        print("Opção inválida!\n")
