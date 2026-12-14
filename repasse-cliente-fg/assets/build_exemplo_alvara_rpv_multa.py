# -*- coding: utf-8 -*-
# EXEMPLO — padrão "Alvará / RPV / Multa Processual" (lançamento único, SEM parcela).
# Mescla as seções 2+3 do template padrão em uma seção única "2. Repasse do <Tipo>",
# com tabela final usando "Referente a" em vez de "Parcela". Troque o título da seção
# conforme o tipo: "2. Repasse do Alvará" / "2. Repasse da RPV" / "2. Repasse da Multa Processual".
# Rodar sempre com: python -X utf8 build_<nome>.py
import build_repasse_html as t

TIPO = "RPV"  # ou "Alvará" / "Multa Processual"

TEMPLATE = t.TEMPLATE.replace(
    '<div class="section-title">2. Valores do Acordo</div>',
    f'<div class="section-title">2. Repasse d{"a" if TIPO != "Alvará" else "o"} {TIPO}</div>'
).replace(
    '''</div>

      <div class="section">
        <div class="section-title">3. Repasse desta Parcela</div>
        <div class="field-grid" style="margin-bottom:12px">
          {campos_parcela}
        </div>''',
    ''''''
).replace(
    '<thead><tr><th>Parcela</th><th>Valor Repassado</th><th>Data do Repasse</th></tr></thead>',
    '<thead><tr><th>Referente a</th><th>Valor Repassado</th><th>Data do Repasse</th></tr></thead>'
)
assert TEMPLATE != t.TEMPLATE  # sanity check — se vier igual, o .replace() não bateu em nada

campos_processo = "\n          ".join([
    t.field("Processo nº", "0000000-00.0000.0.00.0000"),  # CNJ real do caso
    t.field("Advogado(a) responsável", "João Furtado Guerini"),
    t.field("Vara / Tribunal", "Vara/Tribunal do caso"),
    t.field("Parte Reclamada", "Nome da parte contrária"),  # trabalhista: "Reclamada"; cível: "Ré"
])

# Seção única: valor total + honorários lado a lado (NUNCA repetir o valor total de novo mais abaixo)
campos_valores = "\n          ".join([
    t.field(f"Valor total d{'a' if TIPO != 'Alvará' else 'o'} {TIPO.lower()}", "R$ 0.000,00", money=True),
    t.field("Honorários advocatícios contratuais (19%)", "R$ 0.000,00", money=True),
])

html = TEMPLATE.format(
    title=f"Repasse <Cliente> - {TIPO}",
    data_doc="Vitória, 16 de dezembro de 2026",
    cliente="Nome Completo do Cliente",
    campos_processo=campos_processo,
    campos_valores=campos_valores,
    parcela_n=TIPO,            # vai na coluna "Referente a"
    parcela_valor="R$ 0.000,00",
    parcela_data="16/12/2026",
    pix="Banco XXX - Nome do Banco | Agência 0000 | Conta 00000-0",  # sem PIX: só dados bancários, sem ressalva
    f_light=t.b64("Light"),
    f_roman=t.b64("Roman"),
    f_medium=t.b64("Medium"),
    f_bold=t.b64("Bold"),
    assinatura=open("signature.b64").read(),
)

with open("repasse_exemplo.html", "w", encoding="utf-8") as f:
    f.write(html)
print("done", len(html))
