- Version Anglaise :

# AI Marketing Campaign Analyst

A personal proof of concept for an AI-powered marketing analytics assistant connected to a local SQLite database through the Model Context Protocol (MCP).

## Business objective

Help marketing teams understand campaign performance, compare acquisition efficiency and identify opportunities for measurable improvement.

## Architecture

Claude Desktop → MCP Server (Python) → SQLite → Verified KPIs → AI recommendations

## Features

- Campaign-level CTR, conversion rate, CPA and ROAS
- Portfolio-level performance based on aggregated SQL results
- Two MCP tools: `get_campaign_metrics` and `get_portfolio_summary`
- Read-only database access and automated MCP integration tests
- Synthetic data, with human-reviewed recommendations

## Getting started

Requirements: Python 3.12+, uv, and Node.js for MCP Inspector.

```bash
uv sync
uv run python seed_data.py
uv run python test_mcp.py
uv run mcp dev server.py
```

## Validation

The sample portfolio contains 3 campaigns, with total spend of 1,250, revenue of 4,100, and 120 conversions.

- Overall ROAS: 3.28
- Overall CPA: 10.42

Both MCP integration checks must pass.

## Limitations

This prototype uses fictional campaign data. ROAS and CPA do not establish incremental impact or profitability. All recommendations require human validation.

## Technologies

Python · SQLite · SQL · MCP · Claude Desktop · uv

## Author

Badredine Saad


------------------------------------------------------------------------------------------------------------------------------------------------------------------

- Version Français :


# Assistant IA d’analyse des campagnes marketing

Prototype personnel d'un assistant d'analyse marketing alimenté par l'intelligence artificielle, connecté à une base de données SQLite locale grâce au Model Context Protocol (MCP).

## Objectif métier

Aider les équipes marketing à comprendre les performances de leurs campagnes, à comparer l'efficacité de leurs investissements et à identifier des pistes d'amélioration mesurables.

## Architecture

Claude Desktop → Serveur MCP (Python) → SQLite → KPI vérifiés → Recommandations IA

## Fonctionnalités

- Analyse du CTR, du taux de conversion, du CPA et du ROAS par campagne
- Calcul des performances globales à partir de résultats SQL agrégés
- Deux outils MCP : `get_campaign_metrics` et `get_portfolio_summary`
- Accès à la base de données en lecture seule et tests d'intégration MCP automatisés
- Données synthétiques et recommandations soumises à validation humaine

## Installation et utilisation

Prérequis : Python 3.12+, uv et Node.js pour MCP Inspector.

```bash
uv sync
uv run python seed_data.py
uv run python test_mcp.py
uv run mcp dev server.py
```

## Validation

Le jeu de données comprend trois campagnes, pour des dépenses totales de 1 250, des revenus de 4 100 et 120 conversions.

- ROAS global : 3,28
- CPA global : 10,42

Les deux tests d'intégration MCP doivent réussir.

## Limites

Ce prototype utilise des données marketing fictives. Le ROAS et le CPA ne permettent pas, à eux seuls, de démontrer l'impact incrémental ou la rentabilité. Toutes les recommandations nécessitent une validation humaine.

## Technologies utilisées

Python · SQLite · SQL · MCP · Claude Desktop · uv

## Auteur

Badredine Saad