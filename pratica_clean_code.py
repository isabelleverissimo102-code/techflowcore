# Constantes em MAIÚSCULO (PEP 8)
DIAS_LIMITE_ALTA = 7
DIAS_LIMITE_MEDIA = 3

PRAZO_PRIORIDADE_ALTA = 1
PRAZO_PRIORIDADE_MEDIA = 3
PRAZO_PRIORIDADE_BAIXA = 5


def classificar_chamados(lista_chamados):
    """Calcula a prioridade e o prazo de atendimento dos chamados."""
    for chamado in lista_chamados:
        urgencia = chamado["urgencia"].lower()
        dias_aberto = chamado["dias_aberto"]

        if urgencia == "alta" or dias_aberto >= DIAS_LIMITE_ALTA:
            prioridade = "ALTA"
            prazo_dias = PRAZO_PRIORIDADE_ALTA
        elif urgencia == "media" or dias_aberto >= DIAS_LIMITE_MEDIA:
            prioridade = "MEDIA"
            prazo_dias = PRAZO_PRIORIDADE_MEDIA
        else:
            prioridade = "BAIXA"
            prazo_dias = PRAZO_PRIORIDADE_BAIXA

        print(
            f"Chamado: {chamado['titulo']} | "
            f"Prioridade: {prioridade} | "
            f"Prazo: {prazo_dias} dias"
        )


if __name__ == "__main__":
    chamados_exemplo = [
        {
            "titulo": "Queda na rede principal",
            "urgencia": "alta",
            "dias_aberto": 1
        },
        {
            "titulo": "Erro no sistema de notas",
            "urgencia": "baixa",
            "dias_aberto": 4
        },
        {
            "titulo": "Atualizar navegador",
            "urgencia": "baixa",
            "dias_aberto": 1
        },
    ]

    classificar_chamados(chamados_exemplo)