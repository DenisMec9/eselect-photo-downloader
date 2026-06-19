# eSelect Photo Downloader

Este repositório contém um conjunto de scripts em Python desenvolvidos para realizar o download automático de fotos originais (com marca d'água) hospedadas no sistema **eSelect** diretamente da fonte, burlando limitações na interface de usuário.

## Funcionalidades
- Extrai e monta URLs de buckets AWS S3 (`high_mobile`) ocultas.
- Baixa centenas de imagens simultaneamente a partir de JSONs da API do site.
- Suporte a múltiplas sub-pastas (grupos/galerias diferentes de um mesmo evento).

## Scripts Principais
- `download_fotos_final.py`: Realiza a leitura das páginas `pagina1.json` e `pagina2.json` e baixa as fotos da pasta padrão (`DENIS==DENIS`).
- `download_grupos.py`: Versão adaptada para extrair imagens de outras pastas / grupos ("Grupo Oficial", "Grupo 02", etc) contornando a repetição do identificador da pasta.

## Outros Scripts (Debug)
Na pasta `debug_scripts/` você pode encontrar scripts que usamos na engenharia reversa do site, incluindo:
- Scrapers utilizando `Playwright` para injetar credenciais invisíveis
- Testes diretos em URLs hospedados no S3
- Extratores de dados DOM para obter identificadores de subpastas

## Requisitos
- Python 3.10+
- Acesso à rede liberado para `s3.amazonaws.com` e `admin.eselectweb.com`.
