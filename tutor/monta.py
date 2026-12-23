# By Bruno Mota - METAbio
"""Monta euclides.md, o arquivo unico que o estudante poe no Claude.

Uso, na raiz do repositorio:
    python3 tutor/monta.py              grava euclides.md
    python3 tutor/monta.py --confere    nao grava; sai com erro se euclides.md nao esta em dia

euclides.md junta, nesta ordem: as regras do tutor (tutor/euclides_skill.md), o plano (curso.md), os enunciados
das listas (listas/listaN/listaN.tex, passados de LaTeX para texto, com os rotulos por extenso), as notas dos
videos, a descricao do applet e o mapa do MQA (fontes/), e o sonho do EuclidesB (sonhos/).  Cada informacao continua morando na sua fonte:
euclides.md nao se edita a mao.  A "edicao" que o arquivo declara sao os oito primeiros digitos do SHA-256 do
seu conteudo, sem o cabecalho; muda sempre que qualquer fonte muda.  O arquivo declara tambem a build em vigor das regras e, se houver, a que
esta em teste.

Antes de montar, duas conferencias.  Toda remissao das regras a uma secao ("secao 6.4") tem de apontar para uma
secao que existe.  O topo do sonho tem de trazer a build em vigor: e por ele que o Euclides de um estudante
descobre que as suas regras ficaram velhas.
"""
import hashlib, pathlib, re, sys

RAIZ = pathlib.Path(__file__).resolve().parent.parent
LISTAS = [0, 1]                       # as listas prontas
REPOSITORIO = 'https://github.com/w40n5k1/matematica-para-MQA'


def le(caminho):
    return (RAIZ / caminho).read_text(encoding='utf-8')


def sem_titulo(texto):
    """O texto de um arquivo Markdown sem a sua primeira linha, que tem de ser o titulo ('# ...')."""
    linhas = texto.strip().split('\n')
    assert linhas[0].startswith('# '), linhas[0]
    return '\n'.join(linhas[1:]).strip()


def tabela(m):
    """Uma tabela tabularx, com \\hline entre as linhas, como tabela de Markdown."""
    linhas = [l.strip() for l in re.split(r'\\\\\s*\\hline', m.group(1).replace('\\hline\n', '', 1)) if l.strip()]
    celulas = [[re.sub(r'\\casa\{([^{}]*)\}', r'**\1**', c.strip()) for c in l.split('&')] for l in linhas]
    saida = ['| ' + ' | '.join(celulas[0]) + ' |', '|' + '---|' * len(celulas[0])]
    saida += ['| ' + ' | '.join(l) + ' |' for l in celulas[1:]]
    return '\n\n' + '\n'.join(saida) + '\n\n'


def lista(n):
    """O enunciado da lista n, de LaTeX para texto.  A matematica fica em LaTeX, entre cifroes."""
    fonte = le(f'listas/lista{n}/lista{n}.tex')
    titulo = re.search(r'\\title\{\\bfseries (.*?)\}\n', fonte).group(1)
    t = fonte[fonte.index(r'\begin{document}') + len(r'\begin{document}'):fonte.index(r'\end{document}')]

    # o que so serve a pagina impressa
    t = re.sub(r'\\maketitle|\\thispagestyle\{fancy\}|\\vspace\{[^{}]*\}|\\centering|\\includegraphics\[[^\]]*\]\{[^{}]*\}', '', t)
    # macros da lista
    onde = re.search(r'\\newcommand\{\\ondeapplet\}\{\\url\{([^{}]*)\}\}', fonte)
    if onde: t = t.replace(r'\ondeapplet', onde.group(1))
    t = re.sub(r'\\url\{([^{}]*)\}', r'\1', t)
    t = re.sub(r'\\ket\{([^{}]*)\}', r'|\1\\rangle', t)
    t = re.sub(r'\\ii(?![A-Za-z])', r'\\hat\\imath', t)
    t = re.sub(r'\\jj(?![A-Za-z])', r'\\hat\\jmath', t)
    t = t.replace('{,}', ',').replace(r'\dots', '...')
    # figura, tabela, quadro «No applet», formula destacada
    t = re.sub(r'\\begin\{figure\}\[H\](.*?)\\caption\{(.*?)\}\s*\\end\{figure\}', lambda m: f'[Figura: {m.group(2)}]', t, flags=re.S)
    t = re.sub(r'\\begin\{center\}.*?\\begin\{tabularx\}\{\\textwidth\}\{[^\n]*\}\n(.*?)\\end\{tabularx\}\s*\\end\{center\}', tabela, t, flags=re.S)
    t = re.sub(r'\\begin\{lab\}\s*(.*?)\s*\\end\{lab\}', lambda m: '\n> **No applet.** ' + m.group(1).replace('\n', '\n> ') + '\n', t, flags=re.S)
    t = re.sub(r'\\\[\s*(.*?)\s*\\\]', lambda m: '\n$$' + m.group(1) + '$$\n', t, flags=re.S)
    # destaque
    t = re.sub(r'\\ex\{([^{}]*)\}', r'«\1»', t)
    t = re.sub(r'\\emph\{([^{}]*)\}', r'*\1*', t)
    t = re.sub(r'\\textbf\{([^{}]*)\}', r'**\1**', t)
    t = re.sub(r'\\texttt\{([^{}]*)\}', r'`\1`', t)

    # estrutura: os rotulos saem por extenso, como no PDF
    estado = {}
    def marca(m):
        if m.group('prob'):
            estado['p'] = m.group('prob')
            return f"\n\n### Problema {m.group('prob')}. {m.group('tprob')}\n\n"
        if m.group('parte'):
            return f"\n\n### Parte {m.group('parte')}. {m.group('tparte')}\n\n"
        if m.group('q'):
            estado['q'] = m.group('q')
            ponto = '' if m.group('semponto') is not None else '.'
            return f"\n\n**({m.group('q')}) {m.group('tq')}{ponto}** "
        if m.group('titen') is not None:                       # item com titulo: Lista 0
            return f"\n\n**({estado['p']}.{m.group('iten')}) {m.group('titen')}.** "
        return f"\n\n- **({estado['q']}.{m.group('iten')})** "    # item sem titulo: listas com partes
    t = re.sub(r'\\prob\{(?P<prob>\d+)\}\{(?P<tprob>[^{}]*)\}'
               r'|\\parte\{(?P<parte>[A-Z])\}\{(?P<tparte>[^{}]*)\}'
               r'|\\q(?P<semponto>\[\])?\{(?P<q>[A-Z]\d+)\}\{(?P<tq>[^{}]*)\}'
               r'|\\iten\{(?P<iten>\d+)\}(?:\{(?P<titen>[^{}]*)\})?', marca, t)

    t = re.sub(r'[ \t]+\n', '\n', t)
    t = re.sub(r'(?<=\S) {2,}', ' ', t)
    t = re.sub(r'\n{3,}', '\n\n', t).strip()
    # nada de LaTeX pode sobrar fora da matematica
    fora = re.sub(r'\$\$.*?\$\$|\$[^$]*\$', '', t, flags=re.S)
    sobra = re.findall(r'\\[A-Za-z]+|[{}]', fora)
    if sobra: sys.exit(f'monta.py: sobrou LaTeX fora da matematica na lista {n}: {sorted(set(sobra))}')
    return f'## Lista {n}. {titulo}\n\n{t}'


def confere_remissoes(regras):
    """Falha se as regras citam uma secao que nao existe."""
    existem = set(re.findall(r'^## (\d+)\. ', regras, flags=re.M)) | set(re.findall(r'^\*\*(\d+\.\d+) ', regras, flags=re.M))
    numero = r'\d+(?:\.\d+)?'
    citadas = set()
    for m in re.finditer(rf'seç(?:ão|ões) ({numero}(?:(?:, | e | a ){numero})*)', regras):
        citadas |= set(re.findall(numero, m.group(1)))
    faltam = citadas - existem
    if faltam: sys.exit(f'monta.py: as regras citam secoes que nao existem: {sorted(faltam)}')


def confere_sonho(sonho, build):
    """Falha se o topo do sonho nao traz a data e a build em vigor das regras."""
    topo = re.search(r'^Atualizado em \d{4}-\d{2}-\d{2}\. Regras em vigor quando foi publicado: build (\S+)\.$', sonho, flags=re.M)
    if not topo: sys.exit('monta.py: o topo de sonhos/Dreams-EuclidesB.md esta fora do formato')
    if topo.group(1) != build: sys.exit(f'monta.py: o sonho diz build {topo.group(1)}, e as regras em vigor sao a {build}')


def monta():
    regras = le('tutor/euclides_skill.md')
    fim = regras.index('-->') + 3
    cabecalho, regras = regras[:fim], regras[fim:]
    build = re.search(r'IN FORCE\s+(\S+)', cabecalho).group(1)
    sonho = le('sonhos/Dreams-EuclidesB.md')
    confere_remissoes(regras)
    confere_sonho(sonho, build)
    listas = ('Os enunciados das listas prontas, tirados das fontes em LaTeX. Os rótulos são os que o estudante vê no PDF: '
              '(2.4) é o item 4 do Problema 2 da Lista 0; (C4.1) é o item 1 da questão C4. De uma lista para outra, cita-se '
              'L0.2.4 e L1.C4.1. A matemática está em LaTeX, entre cifrões. Os quadros «No applet» da Lista 0 aparecem como citação.\n\n'
              + '\n\n'.join(lista(n) for n in LISTAS))
    partes = [('I', 'Regras do tutor', sem_titulo(regras)),
              ('II', 'O plano do curso', sem_titulo(le('curso.md'))),
              ('III', 'As listas', listas),
              ('IV', 'Notas dos vídeos da série Essence of linear algebra', sem_titulo(le('fontes/3b1b_algebra_linear.md'))),
              ('V', 'O applet «Matrizes e Vetores no plano»', sem_titulo(le('fontes/applet.md'))),
              ('VI', 'Mapa do MQA', sem_titulo(le('fontes/mqa_mapa.md'))),
              ('VII', 'Cópia do sonho do EuclidesB', sem_titulo(sonho))]
    corpo = '\n\n'.join(f'# Parte {numero}. {titulo}\n\n{texto}' for numero, titulo, texto in partes) + '\n'
    edicao = hashlib.sha256(corpo.encode('utf-8')).hexdigest()[:8]
    pendente = re.search(r'(\S+)\s+PENDING', cabecalho)
    estado = f'regras em vigor: build {build}' + (f'; em teste: build {pendente.group(1)}' if pendente else '')
    abertura = (f'# Euclides: o tutor do curso Matemática para o MQA\n\n'
                f'Este arquivo é o Euclides inteiro, para ser posto num Projeto do Claude. Edição {edicao}; {estado}. '
                f'Foi gerado por `tutor/monta.py` a partir das fontes do repositório {REPOSITORIO} e não se edita à mão. '
                f'Os nomes de arquivo citados no texto (`curso.md`, `fontes/...`, `listas/...`, `sonhos/...`) são os das fontes no repositório; '
                f'o conteúdo deles está nas Partes II a VII.\n\n')
    return cabecalho + '\n\n' + abertura + corpo, edicao


if __name__ == '__main__':
    texto, edicao = monta()
    destino = RAIZ / 'euclides.md'
    if '--confere' in sys.argv:
        if not destino.is_file() or destino.read_text(encoding='utf-8') != texto:
            sys.exit('monta.py: euclides.md nao esta em dia; rode python3 tutor/monta.py')
        print(f'euclides.md em dia: edicao {edicao}')
    else:
        destino.write_text(texto, encoding='utf-8')
        print(f'euclides.md: edicao {edicao}, {len(texto.encode("utf-8"))} bytes')
