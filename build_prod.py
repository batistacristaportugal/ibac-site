# -*- coding: utf-8 -*-
"""
Build de producao do site da IBAC.

Gera a pasta deploy/ pronta a publicar no Cloudflare Pages:
index.html, assets/, robots.txt e sitemap.xml.

Correr:  python3 build_prod.py
"""
import io
import os
import re
import shutil
import sys
from datetime import date

try:
    from urllib.parse import quote          # python 3
except ImportError:
    from urllib import quote                # python 2

SRC = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(SRC, 'deploy')

# ---- Configuracao unica do site -------------------------------------------
# Tudo o que muda vive aqui. Os templates usam tokens {{nome}}.
SITE_URL = 'https://ibacportugal.pt'

# Numero da igreja, sem espacos nem sinal de mais. Vive aqui e so aqui.
TELEFONE = '351926615020'


def whatsapp(texto=None):
    """Link do WhatsApp, com mensagem ja escrita quando faz sentido."""
    base = 'https://wa.me/' + TELEFONE
    return base if texto is None else base + '?text=' + quote(texto)


DADOS = {
    'site_url': SITE_URL,
    'ano':      str(date.today().year),

    # Contactos.
    'whatsapp':   whatsapp(),
    'wa_geral':    whatsapp('Olá! Vim pelo site da IBAC e gostava de falar convosco.'),
    'wa_visita':   whatsapp('Olá! Vim pelo site da IBAC e queria visitar a igreja num domingo.'),
    'wa_servir':   whatsapp('Olá! Vim pelo site e gostava de servir num departamento da IBAC.'),
    'wa_lider':    whatsapp('Olá! Vim pelo site e gostava de falar com um líder da IBAC.'),
    'wa_casais':   whatsapp('Olá! Vim pelo site da IBAC e queria inscrever-me no curso para casais.'),
    'wa_teologia': whatsapp('Olá! Vim pelo site da IBAC e queria inscrever-me no curso de teologia.'),
    'wa_secretaria': whatsapp('Olá! Vim pelo site da IBAC e queria falar com a secretaria.'),
    # um por evento
    # bilhetes do workshop do Aposan: link de pagamento do Stripe
    'bilhete_aposan': 'https://buy.stripe.com/6oU9ATcMo2IG7Sw27sf3a03',
    'wa_aposan':   whatsapp('Olá! Vi a página do Workshop do Alexandre Aposan e queria tirar uma dúvida.'),
    # endereco da pagina do workshop, usada no canonical, no og e nos dados estruturados
    'url_workshop': SITE_URL + '/workshopaposan/',
    'email':      'geral@ibacportugal.pt',                         # POR PREENCHER: email oficial
    'maps':       'https://maps.app.goo.gl/MXZnZDEoUqTcaqUt9',

    # Dizimos e ofertas.
    'mbway':    '+351 926 615 020',
    'iban':     'PT50 0010 0000 6113 1700 0010 4',
}

# Pedacos partilhados, injectados nos templates pelo token com o mesmo nome.
# A folha de estilo vive num ficheiro so, para as duas paginas nunca divergirem.
PARCIAIS = {
    'estilo': 'estilo.css',
    'simbolo': 'simbolo.svg',               # simbolo oficial, na cor do texto
}

PAGINAS = [
    ('index_template.html', 'index.html'),
    # a pagina do workshop do Aposan saiu a 20 dez 2026, depois do evento.
    # O endereco /workshopaposan vai para a pagina da igreja (ficheiro _redirects).
]

FICHEIROS_RAIZ = ['robots.txt', 'sitemap.xml', '_redirects']

ASSET_RE = re.compile(r"assets/[A-Za-z0-9_\-/.]+\.(?:jpg|jpeg|png|webp|svg|mp4|ico|woff2?)")
TOKEN_RE = re.compile(r"\{\{([a-z_]+)\}\}")


def ler(caminho):
    return io.open(os.path.join(SRC, caminho), encoding='utf-8').read()


def falhar(msg):
    print('ERRO: ' + msg)
    sys.exit(1)


def render(template):
    html = ler(template)
    for chave, ficheiro in PARCIAIS.items():
        html = html.replace('{{' + chave + '}}', ler(ficheiro).rstrip('\n'))
    for chave, valor in DADOS.items():
        html = html.replace('{{' + chave + '}}', valor)
    sobras = set(TOKEN_RE.findall(html))
    if sobras:
        falhar('tokens por substituir em %s: %s' % (template, ', '.join(sorted(sobras))))
    return html


def main():
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    os.makedirs(os.path.join(OUT, 'assets'))

    usados = set()
    for template, destino in PAGINAS:
        html = render(template)
        alvo = os.path.join(OUT, destino)
        pasta = os.path.dirname(alvo)
        if pasta and not os.path.isdir(pasta):
            os.makedirs(pasta)
        io.open(alvo, 'w', encoding='utf-8').write(html)
        usados.update(ASSET_RE.findall(html))
        print('  pagina  %s' % destino)

    # copia so os assets referidos pelas paginas
    for rel in sorted(usados):
        origem = os.path.join(SRC, rel)
        if not os.path.isfile(origem):
            falhar('asset em falta: %s' % rel)
        alvo = os.path.join(OUT, rel)
        os.makedirs(os.path.dirname(alvo), exist_ok=True)
        shutil.copy2(origem, alvo)
        print('  asset   %s' % rel)

    for nome in FICHEIROS_RAIZ:
        if os.path.isfile(os.path.join(SRC, nome)):
            conteudo = ler(nome).replace('{{site_url}}', SITE_URL)
            io.open(os.path.join(OUT, nome), 'w', encoding='utf-8').write(conteudo)
            print('  raiz    %s' % nome)

    # aviso final sobre dados ainda por preencher
    faltas = [k for k, v in DADOS.items() if 'XXX' in v or '0000 0000' in v]
    print('\nBuild concluido em deploy/')
    if faltas:
        print('AVISO: ainda por preencher em build_prod.py: %s' % ', '.join(faltas))


if __name__ == '__main__':
    main()
