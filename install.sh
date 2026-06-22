#!/usr/bin/env bash
# ============================================================
# Instala/atualiza a config do macro keypad em qualquer máquina.
#
# O que faz:
#   1. Baixa o ch57x-keyboard-tool (se ainda não existir)
#   2. Remove a quarentena do macOS
#   3. Valida e envia a config pro teclado
#
# Uso:
#   ./install.sh                  # usa meu-teclado.yaml
#   ./install.sh outra-config.yaml
# ============================================================
set -euo pipefail

VERSION="v1.7.0"
CONFIG="${1:-meu-teclado.yaml}"
BIN="./ch57x-keyboard-tool"

cd "$(dirname "$0")"

# --- Descobre a plataforma -----------------------------------------------
case "$(uname -s)" in
  Darwin) ASSET="ch57x-keyboard-tool-universal-apple-darwin.tar.gz" ;;
  Linux)  ASSET="ch57x-keyboard-tool-x86_64-unknown-linux-gnu.tar.gz" ;;
  *) echo "Plataforma não suportada por este script: $(uname -s)"; exit 1 ;;
esac

# --- Baixa o binário se preciso ------------------------------------------
if [ ! -x "$BIN" ]; then
  echo "==> Baixando ch57x-keyboard-tool $VERSION ..."
  URL="https://github.com/kriomant/ch57x-keyboard-tool/releases/download/${VERSION}/${ASSET}"
  curl -fsSL -o ch57x.tar.gz "$URL"
  tar -xzf ch57x.tar.gz
  rm -f ch57x.tar.gz
  chmod +x "$BIN"
  # Remove quarentena no macOS (senão o Gatekeeper bloqueia)
  if [ "$(uname -s)" = "Darwin" ]; then
    xattr -d com.apple.quarantine "$BIN" 2>/dev/null || true
  fi
fi

# --- Valida e envia -------------------------------------------------------
echo "==> Validando $CONFIG ..."
"$BIN" validate < "$CONFIG"

echo "==> Enviando config pro teclado (precisa de sudo) ..."
sudo "$BIN" upload < "$CONFIG"

echo "==> Pronto! Config '$CONFIG' aplicada."
