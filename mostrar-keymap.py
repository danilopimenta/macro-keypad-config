#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Desenha o layout do macro keypad (12 teclas + 2 knobs) lendo o YAML
do ch57x-keyboard-tool e mostrando, camada por camada, o que cada
tecla faz.

Uso:
    python3 mostrar-keymap.py [arquivo.yaml]   (padrao: meu-teclado.yaml)
"""

import sys
import os
import unicodedata
import yaml


def dwidth(s):
    """Largura de exibicao no terminal (emoji/CJK contam 2)."""
    w = 0
    for ch in s:
        if unicodedata.east_asian_width(ch) in ("W", "F") or ord(ch) >= 0x1F000:
            w += 2
        else:
            w += 1
    return w


def fit(s, width):
    """Trunca/preenche 's' p/ ocupar exatamente 'width' colunas de exibicao."""
    out = ""
    used = 0
    for ch in s:
        cw = 2 if (unicodedata.east_asian_width(ch) in ("W", "F") or ord(ch) >= 0x1F000) else 1
        if used + cw > width:
            break
        out += ch
        used += cw
    return out + " " * (width - used)

# ----------------------------------------------------------------------
# Tradutores: codigo da tecla -> simbolo curto + descricao amigavel (pt-BR)
# ----------------------------------------------------------------------

MOD_SYMBOL = {
    "cmd": "⌘", "win": "⊞", "ctrl": "⌃", "rctrl": "⌃",
    "shift": "⇧", "rshift": "⇧", "alt": "⌥", "opt": "⌥",
    "ralt": "⌥", "ropt": "⌥", "rcmd": "⌘", "rwin": "⊞",
}

KEY_SYMBOL = {
    "left": "←", "right": "→", "up": "↑", "down": "↓",
    "enter": "⏎", "space": "␣", "tab": "⇥", "escape": "⎋",
    "backspace": "⌫", "delete": "⌦",
    "home": "Home", "end": "End", "pageup": "PgUp", "pagedown": "PgDn",
    "insert": "Ins",
    "play": "Play", "prev": "Prev", "next": "Next", "mute": "Mute",
    "volumeup": "Vol+", "volumedown": "Vol-",
    "click": "Click", "wheelup": "Scr+", "wheeldown": "Scr-",
}

# Descricao amigavel por acao completa (tem prioridade sobre o automatico)
FRIENDLY = {
    "cmd-c": "Copiar", "cmd-v": "Colar", "cmd-x": "Recortar",
    "cmd-z": "Desfazer", "cmd-shift-z": "Refazer",
    "cmd-a": "Sel. tudo", "cmd-f": "Buscar", "cmd-s": "Salvar",
    "cmd-t": "Nova aba", "cmd-w": "Fechar aba",
    "cmd-shift-t": "Reabrir aba", "cmd-shift-4": "Print area",
    "cmd-minus": "Zoom -", "cmd-equal": "Zoom +", "cmd-0": "Zoom reset",
    "prev": "Faixa ant.", "play": "Play/Pause", "next": "Prox. faixa",
    "mute": "Mudo", "home": "Inicio", "end": "Fim",
    "pageup": "Pag. acima", "pagedown": "Pag. abaixo",
    "left": "Seta esq.", "right": "Seta dir.",
    "up": "Seta cima", "down": "Seta baixo", "enter": "Enter",
    "volumeup": "Volume +", "volumedown": "Volume -",
    "click": "Clique mouse",
    "shift": "Shift ⇧", "ctrl": "Control ⌃", "rctrl": "Control ⌃",
    "opt": "Option ⌥", "alt": "Option ⌥", "cmd": "Command ⌘",
    "win": "Command ⌘",
}


def symbol(action):
    """Converte 'cmd-shift-4' -> '⌘⇧4' (forma curta p/ a caixa)."""
    if action is None or action == "":
        return "—"
    a = str(action).lower()
    if a in MOD_SYMBOL:          # modificador sozinho (ex: "shift" -> ⇧)
        return MOD_SYMBOL[a]
    if a in KEY_SYMBOL:
        return KEY_SYMBOL[a]
    parts = a.split("-")
    mods = [MOD_SYMBOL[p] for p in parts[:-1] if p in MOD_SYMBOL]
    last = parts[-1]
    last_sym = KEY_SYMBOL.get(last, last.upper())
    return "".join(mods) + last_sym


def describe(action):
    """Descricao amigavel para a legenda."""
    if action is None or action == "":
        return "(vazio)"
    a = str(action).lower()
    if a in FRIENDLY:
        return FRIENDLY[a]
    # F-keys = gatilho livre p/ abrir app
    if a.startswith("f") and a[1:].isdigit() and 13 <= int(a[1:]) <= 24:
        return "App " + a.upper()
    return symbol(action)


# ----------------------------------------------------------------------
# Desenho
# ----------------------------------------------------------------------

CW = 13  # largura interna de cada celula


def cell_lines(idx, action):
    """Duas linhas de uma celula: numero+simbolo (alinhado a dir) e descricao."""
    sym = symbol(action)
    desc = describe(action)
    num = str(idx)
    gap = CW - 2 - dwidth(num) - dwidth(sym)   # 1 espaco em cada borda
    gap = max(gap, 1)
    top = " " + num + " " * gap + sym
    top = fit(top, CW)
    bot = " " + fit(desc, CW - 1)
    return top, bot


def draw_layer(n, layer):
    buttons = layer.get("buttons", [])
    knobs = layer.get("knobs", [])

    title = " CAMADA {} ".format(n)
    bar = "═" * (CW * 4 + 5)
    print("╔" + bar + "╗")
    print("║" + title.ljust(CW * 4 + 5) + "║")
    print("╚" + bar + "╝")

    sep_top = "┌" + "┬".join(["─" * CW] * 4) + "┐"
    sep_mid = "├" + "┼".join(["─" * CW] * 4) + "┤"
    sep_bot = "└" + "┴".join(["─" * CW] * 4) + "┘"

    idx = 1
    print(sep_top)
    for r, row in enumerate(buttons):
        tops, bots = [], []
        for action in row:
            t, b = cell_lines(idx, action)
            tops.append(t)
            bots.append(b)
            idx += 1
        print("│" + "│".join(tops) + "│")
        print("│" + "│".join(bots) + "│")
        print(sep_bot if r == len(buttons) - 1 else sep_mid)

    # Knobs
    if knobs:
        print()
        for ki, k in enumerate(knobs, 1):
            ccw = describe(k.get("ccw"))
            press = describe(k.get("press"))
            cw = describe(k.get("cw"))
            print("  🎛  KNOB {}:  ⟲ girar esq → {:<14}"
                  "  ⏷ apertar → {:<10}  ⟳ girar dir → {}"
                  .format(ki, ccw, press, cw))
    print()


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "meu-teclado.yaml"
    if not os.path.exists(path):
        sys.exit("Arquivo nao encontrado: " + path)

    with open(path, encoding="utf-8") as f:
        cfg = yaml.safe_load(f)

    layers = cfg.get("layers", [])
    orient = cfg.get("orientation", "normal")

    print()
    print("⌨️  MACRO KEYPAD — {} teclas + {} knobs   (orientacao: {})"
          .format(cfg.get("rows", 3) * cfg.get("columns", 4),
                  cfg.get("knobs", 0), orient))
    print("   Arquivo: {}   |   {} camada(s) — troca pelo botao lateral"
          .format(path, len(layers)))
    print()

    for i, layer in enumerate(layers, 1):
        draw_layer(i, layer)


if __name__ == "__main__":
    main()
