# config-keyboard

Configuração do meu **macro keypad de 12 teclas + 2 knobs** (VID `0x1189` / PID `0x8842`),
usado com a ferramenta [`ch57x-keyboard-tool`](https://github.com/kriomant/ch57x-keyboard-tool).

O repositório guarda só o que é meu (a config e um visualizador). O binário da
ferramenta é re-baixado automaticamente pelo `install.sh` — por isso dá pra
reinstalar em qualquer máquina com um comando só.

## Layout físico

```
  [ 1 ][ 2 ][ 3 ][ 4 ]        (KNOB 1)
  [ 5 ][ 6 ][ 7 ][ 8 ]
  [ 9 ][10 ][11 ][12 ]        (KNOB 2)
```

O botão na **lateral** alterna entre as 3 camadas:

1. **Atalhos do dia a dia** — copiar/colar/recortar/desfazer, salvar, buscar + modificadores
2. **Abrir apps/scripts** — manda `F13`..`F24` (associe a apps via Raycast/Atalhos/Karabiner)
3. **Mídia + navegação** — play/prev/next/mute, setas, Home/End/PgUp/PgDn

## Instalar em outra máquina

```bash
git clone git@github.com:danilopimenta/config-keyboard.git
cd config-keyboard
./install.sh
```

O script baixa o `ch57x-keyboard-tool`, remove a quarentena (macOS), valida e
envia a config pro teclado. Para usar outra config:

```bash
./install.sh outra-config.yaml
```

## Visualizar o mapeamento

```bash
python3 mostrar-keymap.py            # usa meu-teclado.yaml
python3 mostrar-keymap.py outra.yaml
```

Requer PyYAML (`pip3 install pyyaml`).

## Editar a config

Edite o `meu-teclado.yaml` e rode `./install.sh` de novo. O
`example-mapping.yaml` lista todas as ações e opções disponíveis.

## Arquivos

| Arquivo | Função |
|---|---|
| `meu-teclado.yaml` | Minha configuração (as 3 camadas) |
| `mostrar-keymap.py` | Desenha o layout no terminal |
| `install.sh` | Baixa a ferramenta e aplica a config |
| `example-mapping.yaml` | Referência de todas as ações disponíveis |
