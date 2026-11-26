"""Gera o dashboard (HTML único) a partir da planilha de clientes.

Uso:
    python scripts/build.py data/clientes.csv dist/dashboard.html
"""
import json, sys
from pathlib import Path
import pandas as pd

UF = {'Acre':'AC','Alagoas':'AL','Amapá':'AP','Amazonas':'AM','Bahia':'BA','Ceará':'CE','Distrito Federal':'DF','Espírito Santo':'ES','Goiás':'GO','Maranhão':'MA','Mato Grosso':'MT','Mato Grosso do Sul':'MS','Minas Gerais':'MG','Pará':'PA','Paraíba':'PB','Paraná':'PR','Pernambuco':'PE','Piauí':'PI','Rio de Janeiro':'RJ','Rio Grande do Norte':'RN','Rio Grande do Sul':'RS','Rondônia':'RO','Roraima':'RR','Santa Catarina':'SC','São Paulo':'SP','Sergipe':'SE','Tocantins':'TO'}
MODULOS = [('Vendas','VENDAS'),('GED','GED'),('Finan','FINAN'),('Portal','PORTAL'),('Com','COM'),('Expert','EXPERT')]

def s(x):
    return '' if pd.isna(x) else str(x).strip()

def plano(valor):
    p = s(valor).upper()
    if p in ('', 'NÃO', 'NAO'):
        return 'Sem plano'
    return p if p in ('P01', 'P02', 'P03', 'P04') else 'Outros'

def main(src, dst):
    df = pd.read_csv(src, encoding='latin-1', sep=None, engine='python').dropna(subset=['CLIENTE'])
    rows = [dict(
        e=s(r['EMPRESA']) or s(r['CLIENTE']),
        m=s(r['MUNICIPIO']),
        u=UF.get(s(r['ESTADO']), ''),
        r=s(r['REGIÃO']),
        s=s(r['STATUS']).capitalize(),
        p=plano(r['LOTEAR']),
        x=[k for k, c in MODULOS if s(r[c]).lower() == 'sim'],
    ) for _, r in df.iterrows()]
    dados = json.dumps(rows, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    tpl = (Path(__file__).parent / 'template.html').read_text(encoding='utf-8')
    Path(dst).parent.mkdir(parents=True, exist_ok=True)
    Path(dst).write_text(tpl.replace('__DATA__', dados), encoding='utf-8')
    print(f'{len(rows)} clientes -> {dst}')

if __name__ == '__main__':
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
