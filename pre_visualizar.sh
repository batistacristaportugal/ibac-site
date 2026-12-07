#!/bin/sh
# Copia o resultado do build para uma pasta local simples e serve na porta 4321.
# O servidor nao consegue ler directamente a pasta do iCloud, dai esta copia.
ORIGEM="$(cd "$(dirname "$0")" && pwd)/deploy"
DESTINO="/private/tmp/ibac-preview"
rm -rf "$DESTINO" && mkdir -p "$DESTINO"
cp -R "$ORIGEM/." "$DESTINO/"
echo "copiado para $DESTINO"
