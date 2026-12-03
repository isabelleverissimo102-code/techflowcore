import json
import urllib.error
import urllib.request


URL_VIACEP = "https://viacep.com.br/ws/{cep}/json/"
URL_COTACAO_USD_BRL = "https://economia.awesomeapi.com.br/json/last/USD-BRL"


def _limpar_cep(cep):
    """Extrai apenas os dígitos do CEP informado."""
    if not isinstance(cep, str):
        return ""
    return "".join(char for char in cep if char.isdigit())


def consultar_cep(cep, timeout=5):
    """
    Consulta um CEP na API pública ViaCEP.

    Retorna um dicionário com dados básicos ou None em caso de erro/CEP inexistente.
    """
    cep_limpo = _limpar_cep(cep)
    if len(cep_limpo) != 8:
        print("Erro: o CEP deve conter exatamente 8 dígitos numéricos.")
        return None

    url = URL_VIACEP.format(cep=cep_limpo)

    try:
        with urllib.request.urlopen(url, timeout=timeout) as resposta:
            conteudo = resposta.read().decode("utf-8")
            dados = json.loads(conteudo)

        if isinstance(dados, dict) and dados.get("erro"):
            print("Aviso: CEP não encontrado na base do ViaCEP.")
            return None

        return {
            "cep": dados.get("cep", cep_limpo),
            "logradouro": dados.get("logradouro", ""),
            "bairro": dados.get("bairro", ""),
            "cidade": dados.get("localidade", ""),
            "uf": dados.get("uf", ""),
        }

    except urllib.error.URLError:
        print("Aviso: falha de conexão ao consultar o ViaCEP.")
        return None
    except (TimeoutError, json.JSONDecodeError, KeyError, TypeError):
        print("Aviso: resposta inválida recebida do ViaCEP.")
        return None
    except Exception:
        print("Aviso: erro inesperado durante a consulta de CEP.")
        return None


def consultar_cotacao_usd_brl(timeout=5):
    """
    Consulta a cotação atual do dólar (USD-BRL) na AwesomeAPI.

    Retorna um float com o valor de compra ('bid') ou None em caso de falha.
    """
    try:
        with urllib.request.urlopen(URL_COTACAO_USD_BRL, timeout=timeout) as resposta:
            conteudo = resposta.read().decode("utf-8")
            dados = json.loads(conteudo)

        cotacao_str = dados["USDBRL"]["bid"]
        cotacao = float(str(cotacao_str).replace(",", "."))

        if cotacao <= 0:
            print("Aviso: cotação retornada inválida.")
            return None

        return cotacao

    except urllib.error.URLError:
        print("Aviso: falha de conexão ao consultar a cotação do dólar.")
        return None
    except (TimeoutError, json.JSONDecodeError, KeyError, TypeError, ValueError):
        print("Aviso: não foi possível interpretar a cotação do dólar.")
        return None
    except Exception:
        print("Aviso: erro inesperado ao buscar cotação.")
        return None


def converter_brl_para_usd(valor_brl, cotacao=None):
    """
    Converte um valor em reais (BRL) para dólares (USD).

    Retorna um dicionário com 'valor_usd' e 'cotacao', ou None se indisponível.
    """
    try:
        valor = float(valor_brl)
        if valor < 0:
            return None

        cotacao_usada = cotacao if cotacao is not None else consultar_cotacao_usd_brl()
        if not cotacao_usada or cotacao_usada <= 0:
            return None

        return {
            "valor_usd": valor / cotacao_usada,
            "cotacao": cotacao_usada,
        }
    except (TypeError, ValueError, ZeroDivisionError):
        return None


if __name__ == "__main__":
    print("--- TESTE RÁPIDO DE INTEGRAÇÕES ---")
    print("Cotação USD-BRL:", consultar_cotacao_usd_brl())
    print("Consulta CEP 01001000:", consultar_cep("01001000"))