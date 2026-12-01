"""Funções do gerenciador de contatos (Desafio do Módulo 02)."""
contatos = []

def adicionar(nome, telefone, email=""):
    contatos.append({
        "nome": nome,
        "telefone": telefone,
        "email": email,
    })
    contatos.sort(key=lambda contato: contato["nome"].lower())


def remover(nome):
    nome = nome.strip().lower()
    contatos[:] = [
        contato for contato in contatos
        if contato["nome"].strip().lower() != nome
    ]


while True:
    print("\n1 - Adicionar contato")
    print("2 - Remover contato")
    print("3 - Listar contatos")
    print("4 - Sair")

    opcao = input("Escolha uma opção: ").strip()

    if opcao == "1":
        nome = input("Nome: ").strip()
        telefone = input("Telefone: ").strip()
        email = input("Email (opcional): ").strip()

        if nome and telefone:
            adicionar(nome, telefone, email)
            print("Contato adicionado!")
        else:
            print("Nome e telefone são obrigatórios.")

    elif opcao == "2":
        nome = input("Nome do contato a remover: ").strip()
        remover(nome)
        print("Contato removido, caso exista.")

    elif opcao == "3":
        if not contatos:
            print("Nenhum contato cadastrado.")
        else:
            for contato in contatos:
                print(
                    f"- {contato['nome']} | "
                    f"{contato['telefone']} | "
                    f"{contato['email'] or 'sem email'}"
                )

    elif opcao == "4":
        print("Encerrando...")
        break

    else:
        print("Opção inválida.")
