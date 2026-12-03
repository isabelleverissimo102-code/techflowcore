from utils import (
    limpar_tela,
    exibir_cabecalho
)

from gerenciador_demandas import menu


def main():
    """Executa o sistema principal TechFlow Core."""

    try:
        limpar_tela()

        exibir_cabecalho("TECHFLOW CORE")

        print("Sistema de Gerenciamento de Demandas")
        print("Bem-vindo ao sistema!")

        menu()

    except KeyboardInterrupt:
        print("\nSistema interrompido pelo usuário.")

    except Exception:
        print("\nOcorreu um erro inesperado no sistema.")

    finally:
        print("\nExecução do TechFlow Core finalizada.")


if __name__ == "__main__":
    main()
    