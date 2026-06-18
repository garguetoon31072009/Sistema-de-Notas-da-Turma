

nomes = []
medias = []

while True:
    print("\n=== SISTEMA DE NOTAS DA TURMA ===")
    print("1 - Cadastrar aluno")
    print("2 - Mostrar alunos")
    print("3 - Tirar aluno")
    print("4 - Relatório")
    print("5 - Sair")

    opcao = input("Escolha uma das opção: ")

   
    if opcao == "1":
        nome = input("Nome do aluno: ")

        if nome in nomes:
            print("Esse aluno já está cadastrado")
        else:
            soma = 0

            for i in range(1, 4):
                while True:
                    nota = float(input(f"Digite a nota {i}: "))

                    if 0 <= nota <= 10:
                        soma += nota
                        break
                    else:
                        print(" Essa nota não é valida por favor digite um valor entre 0 e 10.")

            media = soma / 3

            nomes.append(nome)
            medias.append(media)

            print("Aluno cadastrado com sucesso")

    
    elif opcao == "2":
        if len(nomes) == 0:
            print("Nenhum aluno cadastrado.")
        else:
            print("\n=== LISTA DE ALUNOS ===")

            for i in range(len(nomes)):
                if medias[i] >= 6:
                    situacao = "Aprovado"
                else:
                    situacao = "Reprovado"

                print(f"Nome: {nomes[i]}")
                print(f"Média: {medias[i]:.2f}")
                print(f"Situação: {situacao}")
                print("-" * 20)

    
    elif opcao == "3":
        nome = input("Digite o nome do aluno que deseja remover: ")

        if nome in nomes:
            posicao = nomes.index(nome)

            nomes.pop(posicao)
            medias.pop(posicao)

            print("Aluno removido")
        else:
            print("Aluno não foi encontrado")

    
    elif opcao == "4":
        if len(nomes) == 0:
            print("Não tem alunos cadastrados")
        else:
            aprovados = 0
            reprovados = 0

            for media in medias:
                if media >= 6:
                    aprovados += 1
                else:
                    reprovados += 1

            media_geral = sum(medias) / len(medias)

            maior_media = max(medias)
            menor_media = min(medias)

            aluno_maior = nomes[medias.index(maior_media)]
            aluno_menor = nomes[medias.index(menor_media)]

            print("\n=== RELATÓRIO FINAL ===")
            print(f"Total de alunos: {len(nomes)}")
            print(f"Aprovados: {aprovados}")
            print(f"Reprovados: {reprovados}")
            print(f"Média geral da turma: {media_geral:.2f}")
            print(f"Maior média: {aluno_maior} ({maior_media:.2f})")
            print(f"Menor média: {aluno_menor} ({menor_media:.2f})")

    
    elif opcao == "5":
        print("Encerrando o sistema...")
        break

    
    else:
        print("Opção inválida por favor tenta denovo.")