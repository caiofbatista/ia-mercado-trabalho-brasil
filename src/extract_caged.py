"""Extração do Novo CAGED -> camada bronze.

Uso:
    python src/extract_caged.py --competencia 2026-11

TODO (Caio):
1. Baixar o arquivo da competência no FTP do PDET (layout Novo CAGED).
2. Ler o arquivo respeitando encoding e separador do layout oficial.
3. Gravar em bronze.caged_raw com a competência e o timestamp de ingestão.
4. Garantir idempotência: rodar duas vezes para a mesma competência
   não duplica registros (apagar e recarregar a competência, ou upsert).
"""
import argparse


def main() -> None:
    parser = argparse.ArgumentParser(description="Extrai uma competência do Novo CAGED")
    parser.add_argument("--competencia", required=True, help="Formato AAAA-MM, ex.: 2026-11")
    args = parser.parse_args()
    raise NotImplementedError(f"Extração da competência {args.competencia} ainda não implementada")


if __name__ == "__main__":
    main()
