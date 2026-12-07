# -*- coding: utf-8 -*-
"""
Prepara as fotografias da igreja para a web.

Le os originais de Fotos/ e escreve versoes webp otimizadas em assets/fotos/,
ja cortadas para o formato onde vao ser usadas no site.

Correr:  python3 preparar_fotos.py     (precisa de Pillow)
"""
import os
from PIL import Image, ImageOps

SRC = os.path.dirname(os.path.abspath(__file__))
ORIG = os.path.join(SRC, 'Fotos')
DEST = os.path.join(SRC, 'assets', 'fotos')

# origem, nome final, (largura, altura), centro do corte (x, y)
RECEITAS = [
    ('DSC00646.jpg', 'culto-louvor',      (1000, 1250), (.5, .45)),   # cartao Domingo
    ('DSC06867.jpg', 'entrada-kids',      (1000, 1250), (.5, .42)),   # cartao Onde estamos
    ('DSC07616.jpg', 'ceia-bandeja',      (1000, 1250), (.5, .5)),    # cartao Ceia
    ('DSC00691.jpg', 'louvor-maos',       (1800,  900), (.5, .45)),   # faixa larga apos os pilares
    ('DSC06870.jpg', 'entrada-equipa',    (1600,  900), (.5, .40)),   # faixa do convite final
    ('DSC00191.jpg', 'congregacao',       (1100,  800), (.5, .45)),   # A Igreja, foto larga
    ('DSC07884.jpg', 'sorriso-entrada',   ( 900, 1150), (.5, .35)),   # A Igreja, foto alta
    ('DSC00560.jpg', 'salao-luz',         (1100,  800), (.5, .5)),    # Novo por aqui
    ('DSC00429.jpg', 'oracao-abraco',     ( 900, 1600), (.5, .42)),   # Servir, formato 9:16
    ('DSC08321.jpg', 'palavra-pulpito',   ( 900, 1150), (.5, .35)),   # A Palavra
    ('DSC07626.jpg', 'ceia-maos',         (1100,  800), (.5, .5)),    # reserva
    ('DSC03613.jpg', 'jovens-louvor',     ( 900, 1150), (.5, .35)),   # jovens
]

# cartazes de evento: mantem o formato original, so reduz e converte
CARTAZES = [
    ('Wj.jpg',              'conf-jovens',      1800),
]


def main():
    os.makedirs(DEST, exist_ok=True)
    total = 0
    for ficheiro, nome, tamanho, centro in RECEITAS:
        origem = os.path.join(ORIG, ficheiro)
        if not os.path.isfile(origem):
            print('  em falta  %s' % ficheiro)
            continue
        im = Image.open(origem)
        im.draft('RGB', (tamanho[0] * 3, tamanho[1] * 3))   # descodifica mais pequeno, muito mais rapido
        im = ImageOps.exif_transpose(im).convert('RGB')
        im = ImageOps.fit(im, tamanho, method=Image.LANCZOS, centering=centro)
        alvo = os.path.join(DEST, nome + '.webp')
        im.save(alvo, 'WEBP', quality=78, method=6)
        kb = os.path.getsize(alvo) // 1024
        total += kb
        print('  %-18s %4dx%-4d  %4d KB' % (nome + '.webp', tamanho[0], tamanho[1], kb))
    destino_cartaz = os.path.join(SRC, 'assets', 'eventos')
    os.makedirs(destino_cartaz, exist_ok=True)
    for ficheiro, nome, largura in CARTAZES:
        origem = os.path.join(ORIG, ficheiro)
        if not os.path.isfile(origem):
            print('  em falta  %s' % ficheiro)
            continue
        im = ImageOps.exif_transpose(Image.open(origem)).convert('RGB')
        if im.width > largura:
            im = im.resize((largura, round(im.height * largura / im.width)), Image.LANCZOS)
        alvo = os.path.join(destino_cartaz, nome + '.webp')
        im.save(alvo, 'WEBP', quality=84, method=6)
        kb = os.path.getsize(alvo) // 1024
        total += kb
        print('  %-18s %4dx%-4d  %4d KB  (cartaz)' % (nome + '.webp', im.width, im.height, kb))

    print('\n%d ficheiros, %d KB no total' % (len(RECEITAS) + len(CARTAZES), total))


if __name__ == '__main__':
    main()
