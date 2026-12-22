# IBAC · Contexto do projeto do site

Documento de contexto do site da IBAC. Serve de memória do projeto para quem continuar o trabalho.

## 1. Marca e regras

- Igreja: IBAC · Igreja Batista Cristã Portugal. Rua da Bela Vista 25, Armazém 3, 2735-184 Agualva-Cacém, concelho de Sintra.
- Cultos de domingo: 10h00 (Culto da manhã) e 18h30 (Culto da Família). Durante a semana: Tempo de Maria à quarta às 7h30, IBAC House à quarta às 20h00 e oração ao sábado às 6h00. Os horários são os da app da igreja.
- Diz-se sempre "departamento", nunca "ministério". A antiga Casa de Lídia chama-se Tempo de Maria.
- Ceia do Senhor: primeiro domingo de cada mês, durante o culto.
- Lema: Amar, Pertencer e Partilhar. É o título do heroi da página.
- Logótipo: a palavra IBAC em maiúsculas e negrito, com "Igreja Batista Cristã Portugal" por baixo em caixa normal e peso regular.
- Redes: Instagram, YouTube e Facebook em @ibacportugal. Linktree em linktr.ee/igrejabatistacristaportugal.
- Idioma de tudo: português de Portugal (PT-PT).
- Regra de escrita fixa: nunca usar hífenes nem travessões como separadores. Usar middots (·), vírgulas e dois pontos.
- Fonte da voz da casa: o Estatuto de Serviço e Conduta IBAC (obreiros voluntários), 35 secções. Os compromissos da secção "Servir" saem daí.

## 2. Sistema visual

- Cores: carmim #CE1145 · carmim escuro #B60D3A · carmim claro #FBE7ED · amarelo do cartaz #F2CF1F · tinta #0E0E10 · areia #F5F3F1 · branco.
- Tipografia: Archivo (títulos, caixa alta, tracking apertado) e Manrope (texto e interface). Caveat só para o traço manuscrito do cartaz.
- Raios: 14, 22, 32 e pílula (999). Faixas grandes com cantos redondos e margem lateral igual à goteira.
- Registo visual: editorial, muita fotografia, títulos enormes, fundo claro com faixas escuras a marcar o ritmo.
- Animação, por camadas:
  - `.entra` e `.mask` · entrada do heroi, só ao carregar a página.
  - `.revelar` · tudo o resto desliza 18px e aparece ao entrar no ecrã. O JavaScript aplica esta classe sozinho a todos os `h2`, rótulos, ledes, citações e parágrafos dentro do `main`, por isso não é preciso marcá-los à mão.
  - `[data-zoom]` · fotografia com zoom conduzido pelo scroll, de 1.16 a 1.00 conforme o cartão atravessa o ecrã. Está nos três cartões do heroi.
  - `.cartao::before` · brilho que atravessa o cartão uma vez, quando ele aparece.
  - `.palco` · quatro feixes de luz que varrem a faixa do evento, como luzes de palco. Os dois últimos desligam-se abaixo de 900px.
  - `.anotacao` · o círculo, o traço e a seta desenhados por cima do "3-4" do cartaz. É um SVG com `viewBox="0 0 1800 850"`, as mesmas medidas da imagem, por isso as coordenadas do desenho são as coordenadas do cartaz. Desenha-se com `pathLength="100"` e `stroke-dashoffset`.
  - Tudo desligado em `prefers-reduced-motion`.

## 3. Stack e ficheiros

- Site estático, sem dependências nem framework. Uma página (a do workshop saiu a 20 de dezembro de 2026).
- `index_template.html`: a página da igreja, com tokens `{{...}}`.
- `workshop_template.html`: a página do workshop do Aposan, para o tráfego pago. Sai em `deploy/workshopaposan/index.html`, ou seja `ibacportugal.pt/workshopaposan`. Ver a secção 7.
- `estilo.css`: a folha de estilo das duas páginas. Não é servida: o `build_prod.py` injecta-a no token `{{estilo}}` de cada template. Uma página nova herda o sistema visual inteiro sem copiar nada.
- `build_prod.py`: injecta as parciais, substitui os tokens, copia só os assets referidos e escreve a pasta `deploy/`. Falha se ficar um token por substituir ou faltar um asset. As páginas estão na lista `PAGINAS` e as parciais em `PARCIAIS`.
- Caminhos dos assets: na página da igreja são relativos (`assets/...`); numa página em subpasta têm de ser absolutos (`/assets/...`), senão resolvem para dentro da subpasta.
- `preparar_fotos.py`: lê os originais de `Fotos/` e escreve os webp otimizados em `assets/fotos/` e `assets/eventos/`. Precisa de Pillow.
- `preparar_momentos.py`: prepara a galeria "Como foi". Lê a pasta indicada na constante `ORIGEM` (hoje `~/Documents/IBC/Editadas`), põe todas as fotografias com 840px de altura e guarda-as em `assets/momentos/`, com a legenda de cada uma na própria receita.
- `preparar_video.sh`: prepara o vídeo do heroi a partir de `Vídeos/IBACsite.mov` e o vídeo do evento a partir de `Vídeos/Junhio_LED.mov`. Precisa de ffmpeg, que não está instalado no sistema. A receita para o obter sem mexer no Mac está no topo do próprio ficheiro.
- `pre_visualizar.sh`: copia o `deploy/` para `/private/tmp/ibac-preview`, que é a pasta servida na pré-visualização local (o servidor não consegue ler directamente a pasta do iCloud).
- `.claude/launch.json`: servidor local na porta 4321.

Fluxo de alteração: editar o template, correr `python3 build_prod.py`, verificar, e publicar.

## 4. Fotografia

Originais em `Fotos/` (ficheiros DSC, 12 a 18 MB cada). As versões web são geradas pelo `preparar_fotos.py` e pesam cerca de 770 KB no total.

| Ficheiro web | Onde aparece |
| --- | --- |
| culto-louvor | cartão "Culto da Família" |
| entrada-kids | cartão "Onde estamos" |
| ceia-bandeja | cartão "Ceia do Senhor" |
| eventos/conf-jovens | cartaz do evento |
| momentos/juninho-01 a 12 | galeria "Como foi", 488 KB no total |
| video/heroi-grande, heroi-movel, capa | fundo do heroi |
| sorriso-entrada, congregacao | colagem da secção "A Igreja" |
| salao-luz, palavra-pulpito | secção "Sou visitante" |
| oracao-abraco | secção "Servir" |
| entrada-equipa | faixa "Guardámos-lhe um lugar" |
| louvor-maos, ceia-maos, jovens-louvor | reserva |

## 5. Vídeo do heroi

O topo da página é um vídeo em fundo, com o texto por cima. O original é `Vídeos/IBACsite.mov`, 2288x832, 39 segundos, 40 MB. As versões web pesam 4,9 MB e 1,8 MB.

- O ficheiro é escolhido em JavaScript: abaixo de 820px de largura carrega o `heroi-movel.mp4`, acima carrega o `heroi-grande.mp4`. Nada é descarregado antes dessa escolha, porque o `<video>` começa sem `src` e com `preload="none"`.
- Arranca em silêncio, em ciclo, sem som e sem controlos. Se o navegador travar o arranque automático, o vídeo começa ao primeiro gesto do visitante. Pausa sozinho quando o separador deixa de estar visível ou quando o heroi sai do ecrã.
- Quem tiver `prefers-reduced-motion` ligado nunca chega a descarregar o vídeo: fica só a `capa.webp`.
- O texto lê-se por cima de dois degradês em `.video-fundo`: um vertical, mais escuro no topo e em baixo, e um radial no canto inferior esquerdo, onde assenta o título.
- A barra de navegação arranca transparente com o texto a branco e passa a clara quando o heroi sai do ecrã. É a classe `.transparente` no `<header>`.
- Os três cartões sobem para cima da base do vídeo, com margem negativa em `.cartoes-heroi`.
- O vídeo não acaba numa aresta: o `.heroi::after` é uma faixa de dissolução, de transparente até `--areia`, que funde a imagem no fundo da página. Fica por baixo do texto (z-index 1 contra 2), por isso não lhe rouba contraste.

## 6. Secção dos próximos eventos

**Retirada a 20 de dezembro de 2026**, por não haver eventos marcados. Para a repor, ir buscar o bloco `#eventos` do `index_template.html` ao commit `e3ba9b4`. O CSS e o JavaScript continuam no sítio. A página `/workshopaposan` (secção 7) também saiu e o endereço vai para a página da igreja, pelo `_redirects`.

Era um só bloco escuro, `#eventos`, com vários cartazes no mesmo palco e separadores por cima. O último foi:

| Artigo | Evento | Quando | Tema |
| --- | --- | --- | --- |
| `#ev-aposan` | Workshop Alexandre Aposan | sex 11 dez · 20h00 (2 horas) · 15 € + 1 kg de alimento · lotação 250 | `aposan`, luz vermelha e laranja, destaque amarelo |

O cartaz do site (`assets/eventos/workshop-aposan.webp`, 1800x850) sai do `site_aposan.py`, na pasta `~/Documents/IBC/Loops`. O botão "Comprar bilhete" usa o token `bilhete_aposan`.

A Conf. Jovens IBAC (3 e 4 out) foi retirada a 21 de novembro, ao entrar o workshop. A Imersão de Finanças (26 set) e o culto com o Pr. Juninho Afram (27 set) foram retirados a 1 de outubro, depois de acontecerem. Os temas `financas` (verde menta #01F5B8) e `juninho` (vermelho #EF0002) ficaram no CSS, prontos a reutilizar. A receita do cartaz em vídeo continua no `preparar_video.sh`, parada atrás de `EVENTO_VIDEO=1`.

Como funciona:

- **Separadores**: avançam sozinhos de 9 em 9 segundos, com barra de progresso no separador ativo. Pausam com o rato por cima, com o foco lá dentro ou com o bloco fora do ecrã. Param de vez quando a pessoa escolhe um, carrega no som, usa as setas do teclado ou desliza com o dedo.
- **Temas**: `data-tema` no artigo, no separador e na secção. Cada tema define no CSS as três cores das luzes de palco (em RGB) e o destaque, o texto das datas e o botão principal. Ao trocar de evento, as luzes apagam-se e voltam na cor nova.
- **Altura estável**: os artigos ficam empilhados na mesma célula da grelha e todas as molduras têm a proporção 1800x850, por isso o bloco não salta ao trocar.
- **Eventos que passam saem sozinhos**: cada artigo tem `data-fim`. Passada essa hora, o JavaScript retira o cartaz, o separador e a linha da agenda com o mesmo `data-fim`. Sem eventos, a secção inteira desaparece. Testado com o relógio adiantado para 27 set e 5 out.
- **Cartaz em vídeo**: o vídeo do Juninho mostra-se inteiro (`object-fit: contain`) sobre uma cópia desfocada da capa. Só descarrega quando esse evento está aberto e à vista, escolhe a versão pequena abaixo de 820px e pausa quando se muda de evento. O botão "Ouvir" liga o som.
- **Com um só evento**: o JavaScript põe a classe `.so-um` e esconde os separadores, sem passagem automática.
- **Riscos**: cada cartaz em imagem pode ter um SVG `.anotacao` com `viewBox="0 0 1800 850"`, desenhado nas coordenadas da própria imagem. Os jovens têm círculo carmim no "3-4"; a Imersão tem círculo preto na data, três riscos de ênfase e uma seta.
- **Contagem**: cada artigo tem o seu relógio, que lê `data-quando`. Durante o evento mostra "Agora".
- **Google**: os três eventos estão em dados estruturados schema.org, num só `@graph` no `<head>`.

Para juntar um evento: copiar um artigo, trocar textos, datas, `data-fim`, cartaz e tema; juntar o separador com o mesmo `aria-controls`; juntar a linha na agenda com o mesmo `data-fim`; criar o link `wa_` no `build_prod.py`; e acrescentar o evento ao `@graph`.

## 7. Página do workshop · `/workshopaposan`

Página só do evento, feita para o tráfego pago do Meta. A página da igreja tem muita
coisa a competir pela atenção; esta tem um objectivo só, comprar bilhete.

- Sai de `workshop_template.html` para `deploy/workshopaposan/index.html`.
- Usa o mesmo sistema visual: o `estilo.css` é o mesmo da página da igreja, e os blocos
  são os mesmos (cartaz escuro com luzes de palco, faixa carmim, mapa, acordeão,
  convite com fotografia). Só acrescenta a barra de compra e meia dúzia de ajustes, no
  `<style>` do próprio template.
- Ordem: cartaz do evento (nome, lede, datas, botão e contagem **acima** da moldura, para
  o botão ficar à vista mal a página abre) · a noite · para quem é · onde é, com mapa ·
  perguntas · convite final.
- **Barra de compra** agarrada ao fundo do ecrã. Aparece sempre que nenhum botão de
  compra da própria página esteja à vista, e desaparece quando um deles aparece. Nunca
  há dois botões iguais no ecrã, nem um ecrã sem nenhum.
- **Depois do evento**: a página lê o `data-fim` do artigo. Passada essa hora, todos os
  botões de compra passam a apontar para a página da igreja, a barra sai e a contagem
  passa a "Obrigado".
- **Google**: `Event` e `FAQPage` em schema.org, no `<head>`. As perguntas da página e as
  do `FAQPage` são as mesmas, e têm de se manter iguais.
- **Partilha**: `assets/eventos/og-workshop.jpg`, 1200x628, gerado a partir do cartaz
  1800x850 com duas barras escuras de 30px. Se o cartaz mudar, é preciso gerar outra vez.
- Os textos saem todos do que já estava no site: horário, check-in, lotação de 250,
  acessibilidade, alimentação e estacionamento. O único dado que não vinha de lá é o
  "nove anos sem tocar em Portugal", que veio dos anúncios que já estão a rodar.

## 8. Galeria "Como foi"

A secção `#momentos` mostra o que já aconteceu, numa tira de fotografias que corre na horizontal. Hoje tem a noite de 27 de setembro com o Pr. Juninho Afram, 12 fotografias.

- Todas as fotografias têm a mesma altura e cada uma guarda o seu formato, por isso retratos e paisagens convivem na mesma fila sem cortes.
- A tira sai da margem do texto e encosta ao bordo direito do ecrã, para se perceber que continua.
- Passa sozinha, uma fotografia de cada vez e em ciclo, e para com o rato em cima ou ao mexer-lhe. Também anda com as setas redondas, com o dedo, arrastando com o rato ou com as setas do teclado quando tem o foco.
- Cada fotografia tem legenda visível e um texto alternativo próprio, escritos na receita do `preparar_momentos.py`.

Para mostrar outro evento: trocar a constante `ORIGEM` e a lista `FOTOS` no `preparar_momentos.py`, correr o script, e actualizar na secção o título, o texto e a lista de figuras.

## 9. Dados ainda por preencher

Estão todos no topo do `build_prod.py`, no dicionário `DADOS`. O build avisa no fim enquanto faltarem.

- `email`: `geral@ibacportugal.pt` é suposição, falta o email oficial.
- O WhatsApp usa o número do MBWAY, +351 926 615 020, por suposição minha. Confirmar que é mesmo o número de contacto da igreja.
- A agenda só mostra o que tem dia e hora. Tenda de Davi e IBACanos entram quando houver horário.

Já preenchidos: `maps` (link curto do Google Maps), `mbway`, `iban` e o WhatsApp.

**WhatsApp** · o número vive numa constante só, `TELEFONE`, no `build_prod.py`. A função `whatsapp(texto)` monta o link `wa.me` com a mensagem já escrita, e cada botão do site tem a sua: `wa_geral`, `wa_visita`, `wa_servir`, `wa_lider`, e uma por evento. O workshop do Aposan usa `bilhete_aposan`, que é o link de pagamento do Stripe (buy.stripe.com). Assim a equipa sabe de onde veio cada pessoa mal abre a conversa. Para mudar o número, muda-se a constante e reconstrói-se.

## 10. Publicação

- Domínio: `ibacportugal.pt` está registado na Amen desde 01/11/2025 e expira a 01/11/2026. Falta confirmar que é da igreja. Livres à data: ibac.pt, igrejaibac.pt, ibacportugal.com.
- Caminho previsto: repositório no GitHub, ligado ao Cloudflare Pages, com o domínio a apontar da Amen para os nameservers do Cloudflare.
- No Cloudflare Pages: framework preset None, build command vazio, output directory `deploy`.
- Deploy automático a cada commit na branch main.
- A página do workshop sai em `deploy/workshopaposan/index.html`, por isso o Cloudflare
  serve-a em `ibacportugal.pt/workshopaposan` sem configuração nenhuma.

## 11. Por fazer

1. Confirmar a propriedade do domínio e os dados da secção 9.
2. Criar o repositório no GitHub e ligar o Cloudflare Pages.
3. **Pixel do Meta na `/workshopaposan`.** Sem ele não se sabe se a página converte
   melhor do que mandar o tráfego direto para o Stripe. Falta o ID do pixel e decidir o
   aviso de cookies, por causa do RGPD. Os botões de compra já estão marcados com
   `data-compra`, por isso é uma linha a ligar o evento de clique.
4. Formulário de contacto e pedido de oração, com uma Cloudflare Pages Function, como no site da CreativeSete.
5. Separar em várias páginas quando houver conteúdo: Sobre, Departamentos, Agenda, Área de obreiros com o Estatuto.

## 12. Símbolo e departamentos (20 de dezembro de 2026)

- Símbolo oficial em `simbolo.svg`, entra nas páginas pelo token `{{simbolo}}` e toma a cor do texto: preto na barra clara, branco sobre o vídeo e no rodapé. Dá uma volta completa ao passar o cursor, para acabar direito.
- Depois de um ponto médio, o texto começa por maiúscula: "10h00 · Em direto".
- Os departamentos passam sozinhos, quatro à vista no computador, um completo no telemóvel (dois no tablet), em ciclo e com setas. Usam o nome real do departamento, sem parênteses: IBAC Music, IBAC Kids, IBAC Jovem, Tempo de Maria (mulheres), Tenda de Davi (homens), Púlpitos, MOOV, Mídia e Marketing. Os cartões são quadrados no computador e retangulares, todos iguais, no telemóvel. Todos têm o nome à mesma altura e a mensagem por baixo.
- No site não se escreve FAESP nem Lar Feliz: diz-se "curso de teologia" e "curso para casais". Intercessão e recepção fazem parte do MOOV.
- Textos em português de Portugal, com a ortografia atual: receção, formação (nunca "treinamento"), "participar em". Mídia e Marketing é o nome do departamento e fica assim.
- Ao clicar no menu, o título de cada secção para sempre a 112px do topo (`irPara`, no JavaScript).

## 13. Secção "A app da IBAC" (`#app`)

- Faixa de ponta a ponta, entre "Servir" e a agenda, com um vídeo em ciclo de 59 segundos e o texto por cima em HTML.
- Vídeos em `assets/video/`: iPhone em `app-grande.mp4` (1920x900) e `app-movel.mp4` (810x1470, até 700px de largura); Android em `app-android-grande.mp4` e `app-android-movel.mp4`, com os mesmos tempos. A escolha iPhone ou Android faz-se nos botões `data-tel` e quem abre num Android vê logo a versão Android. No texto, o que muda está em `.so-iphone` e `.so-android`. Só se descarregam quando a pessoa se aproxima da secção.
- Cada passo do texto tem em `data-ini` o segundo do vídeo em que começa. Mudando os tempos do vídeo, mudam-se estes.
- O vídeo é feito fora deste repositório, em `escala-midia/apresentacao/fontes-site` (`captar.mjs`, `filme.html`, `filmar.mjs`, `juntar.swift`).
- Os ecrãs não mostram eventos com data nem nomes de professores, e os cursos aparecem como "Teologia" e "Curso para casais". Da área reservada só se mostra a página de entrada, nunca o que está lá dentro (decisão de 22 de dezembro de 2026).
- Para testar localmente é preciso um servidor que aceite pedidos parciais (Range); o `python3 -m http.server` não deixa saltar no vídeo.
