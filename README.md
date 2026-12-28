# IA no Mercado de Trabalho Brasileiro

Pipeline de dados que cruza a exposição das ocupações à IA generativa com o
emprego formal brasileiro (Novo CAGED), atualizado mensalmente, com custo zero.

## Perguntas que o projeto responde

- Quais ocupações estão mais expostas à IA?
- Elas estão contratando mais ou menos que a média?
- O salário das ocupações expostas está subindo ou caindo?
- Como isso varia por UF, setor e escolaridade?

## Arquitetura

```
Novo CAGED (mensal) ──┐
Índice exposição IA ──┼─► GitHub Actions (cron mensal + manual)
IBGE/SIDRA (PNAD) ────┘     Python: extração + validação + carga
                                   │
                                   ▼
                         Neon Postgres (free)
                         bronze → silver → gold (dbt + testes)
                                   │
                                   ▼
                         Export JSON ──► GitHub Pages (dashboard)
```

## Fontes

- **Novo CAGED** (Ministério do Trabalho/PDET): admissões e desligamentos por
  ocupação (CBO), UF, setor, salário e escolaridade.
- **Índice de exposição à IA por ocupação**: estudos públicos mapeados para a
  CBO em `data/exposicao_ia_cbo.csv` (metodologia documentada abaixo).
- **PNAD Contínua** via API do IBGE (SIDRA): desemprego e informalidade.

## Como rodar localmente

```bash
docker compose up -d          # Postgres local
pip install -r requirements.txt
python src/extract_caged.py --competencia 2026-11
cd dbt && dbt run && dbt test
python src/export_dashboard.py
```

## Decisões e limitações

- (preencher ao longo do projeto: mapeamento ocupação→exposição, agregação
  para caber no free tier, limitações do CAGED como retrato só do emprego formal)

## Autor

Caio Batista — Analista de Dados Sênior | Engenharia de Dados & BI
[LinkedIn](https://www.linkedin.com/in/caiofb)
