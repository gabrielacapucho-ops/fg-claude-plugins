# FG Marketplace (Claude Code)

Marketplace privado de plugins da Furtado Guerini Advocacia para o Claude Code.

## Plugins disponíveis

- **repasse-cliente-fg** — Repasse de Valores a Cliente: identificação do lançamento no Nibo, cálculo de honorários/sucumbência, geração do Comunicado de Repasse em PDF (template HTML → Chrome headless) e anexo/salvamento no Drive.

## Instalação (local, por máquina)

```
/plugin marketplace add "<caminho ou URL deste repositório>"
/plugin install repasse-cliente-fg@fg-marketplace
```

## Instalação como catálogo da organização

Para aparecer na aba "Plugins" do Claude para toda a organização, um administrador precisa registrar este repositório git como marketplace oficial da organização (isso não é feito pela instalação local acima).

## Estrutura

```
Plugins/
  .claude-plugin/marketplace.json   — índice do marketplace (lista de plugins)
  repasse-cliente-fg/
    .claude-plugin/plugin.json      — metadados do plugin
    commands/RepasseCliente.md      — comando /RepasseCliente
    assets/                         — template HTML, fontes, assinatura, exemplos
```
