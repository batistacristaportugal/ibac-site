# Site da IBAC · Igreja Batista Cristã Portugal

Site estático. Sem framework, sem dependências no navegador. Uma página, a da igreja. A do Workshop do Alexandre Aposan saiu depois do evento e o endereço `/workshopaposan` vai para a página da igreja.

## Como trabalhar

```sh
python3 build_prod.py      # gera a pasta deploy/
./pre_visualizar.sh        # copia deploy/ para /private/tmp/ibac-preview
```

A pré-visualização local corre na porta 4321, a partir da configuração em `.claude/launch.json`.

Para regenerar as fotografias a partir dos originais em `Fotos/` (precisa de Pillow):

```sh
python3 preparar_fotos.py
```

## Estrutura

- `index_template.html` · a página da igreja, com tokens `{{...}}`
- `workshop_template.html` · a página do workshop, com os mesmos tokens
- `estilo.css` · a folha de estilo das duas páginas. Não é servida: o build injecta-a no token `{{estilo}}` de cada template
- `build_prod.py` · injecta as parciais, substitui os tokens e copia os assets para `deploy/`. As páginas estão na lista `PAGINAS`
- `preparar_fotos.py` · originais em `Fotos/` para webp em `assets/`
- `preparar_momentos.py` · galeria "Como foi"
- `preparar_video.sh` · vídeo do heroi e dos eventos (precisa de ffmpeg)
- `deploy/` · o que vai para o Cloudflare Pages

Numa página em subpasta, como a do workshop, os caminhos dos assets têm de ser absolutos (`/assets/...`).

## Cloudflare Pages

Framework preset `None`, build command vazio, output directory `deploy`. Deploy automático a cada commit na `main`.

## Por preencher

O email oficial e duas linhas da agenda. Vivem no dicionário `DADOS`, no topo do `build_prod.py`, e o build avisa enquanto estiverem por preencher.

Contexto completo do projeto: `CLAUDE.md`.
