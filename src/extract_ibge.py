"""Extração da PNAD Contínua via API SIDRA/IBGE -> camada bronze.

TODO (Caio):
1. Definir as séries de contexto (taxa de desocupação, informalidade).
2. Consultar a API do SIDRA e gravar em bronze.pnad_raw com timestamp.
3. Idempotência por período de referência.
"""


def main() -> None:
    raise NotImplementedError("Extração IBGE/SIDRA ainda não implementada")


if __name__ == "__main__":
    main()
