def validar_texto(texto):
    """Verifica se um texto foi preenchido."""
    return isinstance(texto, str) and bool(texto.strip())


def validar_prioridade(prioridade):
    """Verifica se a prioridade informada é válida."""
    if not isinstance(prioridade, str):
        return False

    prioridades_validas = ["Baixa", "Média", "Alta"]
    return prioridade.strip().casefold() in [
        item.casefold() for item in prioridades_validas
    ]


def formatar_cep(cep):
    """Valida e formata o CEP no padrão 00000-000."""
    if not isinstance(cep, str):
        return None

    cep = "".join(c for c in cep if c.isdigit())

    if len(cep) == 8:
        return f"{cep[:5]}-{cep[5:]}"

    return None
