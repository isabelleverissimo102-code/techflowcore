from utils import validar_texto, validar_prioridade, formatar_cep


# Lista que armazena as demandas em memória
demandas = []

STATUS_VALIDOS = ["Pendente", "Em andamento", "Concluída"]


def ler_entrada(mensagem):
    """Lê uma entrada do usuário com proteção contra interrupções."""
    try:
        return input(mensagem).strip()
    except (KeyboardInterrupt, EOFError):
        print("\nEntrada interrompida.")
        return None
    except Exception:
        print("\nErro inesperado ao receber entrada.")
        return None


def validar_status(status):
    """Verifica se o status informado é válido."""
    if not isinstance(status, str):
        return False

    return status.strip().casefold() in [
        item.casefold() for item in STATUS_VALIDOS
    ]


def normalizar_status(status):
    """Padroniza o status informado."""
    for item in STATUS_VALIDOS:
        if status.strip().casefold() == item.casefold():
            return item
    return status


def cadastrar_demanda():
    """Cadastra uma nova demanda com validação de dados."""
    try:
        print("\n--- CADASTRAR DEMANDA ---")

        id_demanda = ler_entrada("Digite o ID: ")
        if id_demanda is None:
            return

        titulo = ler_entrada("Digite o título: ")
        if titulo is None:
            return

        solicitante = ler_entrada("Digite o solicitante: ")
        if solicitante is None:
            return

        prioridade = ler_entrada("Digite a prioridade: ")
        if prioridade is None:
            return

        cep = ler_entrada("Digite o CEP: ")
        if cep is None:
            return

        cidade = ler_entrada("Digite a cidade: ")
        if cidade is None:
            return

        status = ler_entrada("Digite o status: ")
        if status is None:
            return

        campos = [
            id_demanda, titulo, solicitante,
            prioridade, cep, cidade, status
        ]

        if not all(validar_texto(campo) for campo in campos):
            print("Erro: nenhum campo pode ficar vazio.")
            return

        if any(demanda["id"] == id_demanda for demanda in demandas):
            print("Erro: esse ID já está cadastrado.")
            return

        if not validar_prioridade(prioridade):
            print("Erro: prioridade inválida. Use Baixa, Média ou Alta.")
            return

        cep_formatado = formatar_cep(cep)

        if not cep_formatado:
            print("Erro: CEP inválido. Digite 8 números.")
            return

        if not validar_status(status):
            print("Erro: status inválido.")
            print("Use Pendente, Em andamento ou Concluída.")
            return

        nova_demanda = {
            "id": id_demanda,
            "titulo": titulo,
            "solicitante": solicitante,
            "prioridade": prioridade.strip().capitalize(),
            "cep": cep_formatado,
            "cidade": cidade,
            "status": normalizar_status(status)
        }

        demandas.append(nova_demanda)
        print("Demanda cadastrada com sucesso!")

    except Exception:
        print("Erro inesperado ao cadastrar demanda.")


def listar_demandas():
    """Exibe todas as demandas cadastradas."""
    try:
        print("\n--- LISTA DE DEMANDAS ---")

        if not demandas:
            print("Nenhuma demanda cadastrada.")
            return

        for demanda in demandas:
            print("-" * 30)
            for campo, valor in demanda.items():
                print(f"{campo.capitalize()}: {valor}")

    except Exception:
        print("Erro ao listar demandas.")


def buscar_demanda():
    """Busca uma demanda pelo ID."""
    try:
        id_busca = ler_entrada("Digite o ID que deseja buscar: ")

        if id_busca is None:
            return

        if not validar_texto(id_busca):
            print("Erro: informe um ID válido.")
            return

        for demanda in demandas:
            if demanda["id"] == id_busca:
                print("Demanda encontrada:")
                print(demanda)
                return

        print("Demanda não encontrada.")

    except Exception:
        print("Erro inesperado ao buscar demanda.")


def atualizar_status():
    """Atualiza o status de uma demanda."""
    try:
        id_busca = ler_entrada("Digite o ID da demanda: ")

        if id_busca is None:
            return

        if not validar_texto(id_busca):
            print("Erro: informe um ID válido.")
            return

        for demanda in demandas:
            if demanda["id"] == id_busca:
                novo_status = ler_entrada("Digite o novo status: ")

                if novo_status is None:
                    return

                if not validar_status(novo_status):
                    print("Erro: status inválido.")
                    print("Use Pendente, Em andamento ou Concluída.")
                    return

                demanda["status"] = normalizar_status(novo_status)
                print("Status atualizado com sucesso!")
                return

        print("Demanda não encontrada.")

    except Exception:
        print("Erro inesperado ao atualizar status.")


def excluir_demanda():
    """Exclui uma demanda pelo ID."""
    try:
        id_busca = ler_entrada("Digite o ID que deseja excluir: ")

        if id_busca is None:
            return

        if not validar_texto(id_busca):
            print("Erro: informe um ID válido.")
            return

        for demanda in demandas:
            if demanda["id"] == id_busca:
                demandas.remove(demanda)
                print("Demanda excluída com sucesso!")
                return

        print("Demanda não encontrada.")

    except Exception:
        print("Erro inesperado ao excluir demanda.")


def menu():
    """Apresenta o menu principal do sistema."""
    try:
        while True:
            print("\n--- TECHFLOW CORE ---")
            print("1 - Cadastrar demanda")
            print("2 - Listar demandas")
            print("3 - Buscar demanda")
            print("4 - Atualizar status")
            print("5 - Excluir demanda")
            print("0 - Sair")

            opcao = ler_entrada("Escolha uma opção: ")
            if opcao is None:
                break

            if opcao == "1":
                cadastrar_demanda()
            elif opcao == "2":
                listar_demandas()
            elif opcao == "3":
                buscar_demanda()
            elif opcao == "4":
                atualizar_status()
            elif opcao == "5":
                excluir_demanda()
            elif opcao == "0":
                print("Encerrando o TechFlow Core...")
                break
            else:
                print("Opção inválida. Tente novamente.")

    except KeyboardInterrupt:
        print("\nSistema interrompido pelo usuário.")

    except Exception:
        print("\nErro inesperado no menu.")

    finally:
        print("Menu finalizado.")


if __name__ == "__main__":
    menu()
    