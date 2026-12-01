#!/usr/bin/env python3
"""Gera o espelho .js do código Apps Script para o Graphify indexar (ele não lê .gs nem JS dentro de .html).

- src/Code.gs            -> .grafo/fontes/servidor/Code.js   (cópia, mesmas linhas)
- src/Index.html <script> -> .grafo/fontes/tela/Index.js     (só o JS; demais linhas em branco,
                                                              então a linha N do .js = linha N do .html)
Uso: python3 tools/espelho_grafo.py && graphify extract .grafo/fontes --code-only --out .
"""
import os, re
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def escreve(caminho, texto):
    os.makedirs(os.path.dirname(caminho), exist_ok=True)
    open(caminho, 'w', encoding='utf-8').write(texto)
def so_scripts(html):
    linhas = html.split('\n'); fora = [''] * len(linhas)
    for m in re.finditer(r'<script>([\s\S]*?)</script>', html):
        ini = html[:m.start(1)].count('\n')
        for k, l in enumerate(m.group(1).split('\n')):
            # o template do Apps Script (<?= ?>) vira string vazia para o parser
            fora[ini + k] = re.sub(r'<\?=?[\s\S]*?\?>', "''", l) if k else re.sub(r'<\?=?[\s\S]*?\?>', "''", l.split('<script>')[-1])
    return '\n'.join(fora)
src = os.path.join(RAIZ, 'src'); dst = os.path.join(RAIZ, '.grafo', 'fontes')
for nome in sorted(os.listdir(src)):
    p = os.path.join(src, nome)
    if nome.endswith('.gs'):
        escreve(os.path.join(dst, 'servidor', nome[:-3] + '.js'), open(p, encoding='utf-8').read())
    elif nome.endswith('.html'):
        escreve(os.path.join(dst, 'tela', nome[:-5] + '.js'), so_scripts(open(p, encoding='utf-8').read()))
print('espelho gerado em .grafo/fontes')
