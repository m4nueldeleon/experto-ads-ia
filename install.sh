#!/usr/bin/env bash
# Instalador de la skill Experto en Ads con IA para Claude Code.
# Uso: curl -fsSL https://raw.githubusercontent.com/m4nueldeleon/experto-ads-ia/main/install.sh | bash
set -euo pipefail

DESTINO="$HOME/.claude/skills/experto-ads-ia"
REPO_URL="https://github.com/m4nueldeleon/experto-ads-ia.git"

echo "📣 Instalando Experto en Ads con IA…"

if ! command -v git >/dev/null 2>&1; then
  echo "❌ Falta git. Instálalo primero:"
  echo "   Mac:    xcode-select --install"
  echo "   Ubuntu: sudo apt install git"
  exit 1
fi

if [ -d "$DESTINO/.git" ]; then
  echo "↻ Ya existe una instalación — actualizando…"
  git -C "$DESTINO" pull --ff-only
else
  mkdir -p "$HOME/.claude/skills"
  git clone --depth 1 "$REPO_URL" "$DESTINO"
fi

if command -v python3 >/dev/null 2>&1; then
  echo "✓ Python 3 encontrado ($(python3 --version 2>&1)) — el generador de documentos está listo."
else
  echo "⚠️  No encontré Python 3. La skill funciona igual (Claude escribe el documento a mano),"
  echo "    pero para generar el HTML y los anexos automáticos instala Python 3:"
  echo "    Mac:    brew install python   (o desde python.org)"
  echo "    Ubuntu: sudo apt install python3"
fi

echo ""
echo "✅ Skill instalada en: $DESTINO"
echo ""
echo "Cómo usarla:"
echo "  1. Crea una carpeta para tus anuncios (ej. mis-anuncios) y abre ahí una terminal"
echo "  2. Escribe: claude"
echo "  3. Dile:    Anuncios para esta semana"
echo "     La primera vez te hará 9 preguntas sobre tu negocio y las guardará en MI-NEGOCIO.md."
