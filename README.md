# Dashboard de carteira de clientes

Dashboard interativo que mostra **onde estão os clientes** (região, estado e cidade) e **o que cada um utiliza** (plano e módulos), gerado a partir da planilha de acompanhamento de clientes.

O resultado é um **único arquivo HTML**, sem backend e sem bibliotecas de JavaScript. Basta abrir no navegador.

## O que o painel mostra

- **Resumo:** total de clientes, ativos, estados, cidades e média de módulos por cliente.
- **Mapa por estado:** grade com os 27 estados (*tile grid*), colorida pela quantidade de clientes. Clicar em um estado filtra todo o painel.
- **Clientes por região** e **principais cidades**.
- **Plano contratado:** P01, P02, P03, P04, Outros e Sem plano.
- **Módulos em uso:** Vendas, GED, Finan, Portal, Com e Expert.
- **Módulos por região:** percentual de adoção de cada módulo em cada região.
- **Lista de clientes** com busca por empresa ou cidade.
- **Filtros** por região, status e estado, que recalculam tudo na hora.
- Tema claro e escuro automático, layout responsivo e navegação por teclado.

## Como funciona

```
CSV (Latin-1)  ->  scripts/build.py (pandas)  ->  JSON embutido  ->  scripts/template.html  ->  dist/dashboard.html
```

1. `build.py` lê o CSV, limpa e normaliza os dados e gera uma lista compacta de registros.
2. Os registros são embutidos como JSON dentro do `template.html`.
3. No navegador, JavaScript puro faz os filtros e as agregações e redesenha o painel a cada interação.

### Tratamento dos dados

| Problema na planilha | Tratamento |
| --- | --- |
| Arquivo em Latin-1 | Leitura com `encoding='latin-1'` |
| Linhas em branco e colunas vazias | Linhas sem `CLIENTE` são descartadas e só as colunas usadas são lidas |
| `Ativo` e `ativo`, espaços extras em `Nordeste ` | `strip()` e padronização de maiúsculas |
| Mais de 25 variações no campo de plano (`P01`, `P01L`, `P01 Light`, `Full Ilimi.`...) | Agrupadas em `P01` a `P04`, `Outros` e `Sem plano` |
| Estado por extenso | Convertido para sigla (UF) para o mapa |

O módulo **OPRT** não é exibido porque nenhum cliente da base atual o utiliza.

## Como usar

Requisitos: Python 3.9+ e pandas.

```bash
pip install -r requirements.txt
python scripts/build.py data/clientes.csv dist/dashboard.html
```

Depois, abra `dist/dashboard.html` no navegador.

### Colunas esperadas no CSV

`CLIENTE`, `EMPRESA`, `MUNICIPIO`, `ESTADO`, `REGIÃO`, `STATUS`, `LOTEAR` (plano), `VENDAS`, `GED`, `FINAN`, `PORTAL`, `COM`, `EXPERT`.

Os módulos são lidos como `Sim` ou `Não`.

## Estrutura do repositório

```
.
├── scripts/
│   ├── build.py          # limpeza dos dados e geração do HTML
│   └── template.html     # layout, estilos e lógica do painel
├── data/                 # coloque aqui o CSV (não versionado)
├── dist/                 # HTML gerado (não versionado)
├── requirements.txt
└── README.md
```

## Privacidade

A planilha e o HTML gerado contêm **nomes de empresas e cidades de clientes**. Por isso as pastas `data/` e `dist/` estão no `.gitignore`. Não faça commit desses arquivos e confira quem pode abrir o dashboard antes de compartilhá-lo.

O script não inclui CNPJ/CPF, telefone nem e-mail no painel.

## Tecnologias

- Python e pandas para preparação dos dados
- HTML, CSS (Grid, variáveis CSS, `color-mix()`) e JavaScript puro para o painel
- Fonte Schibsted Grotesk via Google Fonts, com fallback para fontes do sistema
