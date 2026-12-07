# -*- coding: utf-8 -*-
"""
Prepara as fotografias da galeria "Como foi".

Le os originais da pasta indicada em ORIGEM e escreve webp com altura fixa em
assets/momentos/. A largura fica livre, para cada foto manter o seu formato na tira.

Correr:  python3 preparar_momentos.py     (precisa de Pillow)
"""
import os
from PIL import Image, ImageOps

SRC = os.path.dirname(os.path.abspath(__file__))
ORIGEM = '/Users/lucas/Documents/IBC/Editadas'
DEST = os.path.join(SRC, 'assets', 'momentos')
ALTURA = 840          # o dobro da altura mostrada no ecra, para ecras retina

# ficheiro de origem, nome final, legenda que aparece por baixo
FOTOS = [
    ('DSC05991.jpg', 'juninho-01-casa-cheia',  'A casa cheia'),
    ('DSC06086.jpg', 'juninho-02-bem-vindo',   'Muito bem-vindo'),
    ('DSC06015.jpg', 'juninho-03-louvor',      'Louvor'),
    ('DSC06254.jpg', 'juninho-04-guitarra',    'Pr. Juninho Afram'),
    ('DSC06103.jpg', 'juninho-05-sorrisos',    'Gente da casa'),
    ('DSC06214.jpg', 'juninho-06-canto',       'A casa a cantar'),
    ('DSC06321.jpg', 'juninho-07-palco',       'Identidade'),
    ('DSC06448.jpg', 'juninho-08-palavra',     'A Palavra'),
    ('DSC06422.jpg', 'juninho-09-oracao',      'Oração'),
    ('DSC06602.jpg', 'juninho-10-abraco',      'Uns pelos outros'),
    ('DSC06510.jpg', 'juninho-11-altar',       'Diante do altar'),
    ('DSC06764.jpg', 'juninho-12-equipa',      'A equipa, no fim'),
]


def main():
    os.makedirs(DEST, exist_ok=True)
    total = 0
    for ficheiro, nome, legenda in FOTOS:
        origem = os.path.join(ORIGEM, ficheiro)
        if not os.path.isfile(origem):
            print('  em falta  %s' % ficheiro)
            continue
        im = Image.open(origem)
        im.draft('RGB', (ALTURA * 3, ALTURA * 3))
        im = ImageOps.exif_transpose(im).convert('RGB')
        largura = round(im.width * ALTURA / im.height)
        im = im.resize((largura, ALTURA), Image.LANCZOS)
        alvo = os.path.join(DEST, nome + '.webp')
        im.save(alvo, 'WEBP', quality=76, method=6)
        kb = os.path.getsize(alvo) // 1024
        total += kb
        print('  %-26s %4dx%-4d  %4d KB  ·  %s' % (nome + '.webp', largura, ALTURA, kb, legenda))
    print('\n%d fotografias, %d KB no total' % (len(FOTOS), total))


if __name__ == '__main__':
    main()
