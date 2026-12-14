# -*- coding: utf-8 -*-
# EXEMPLO — padrão "Acordo/parcelamento judicial" (3 seções, numeração de parcela).
# Use como base ao criar build_<nome_do_cliente>.py para um caso novo deste tipo.
# Rodar sempre com: python -X utf8 build_<nome>.py  (nunca heredoc — corrompe acentuação)
import build_repasse_html as t

TEMPLATE = t.TEMPLATE  # sem alterações — este é o layout padrão (3 seções)

campos_processo = "\n          ".join([
    t.field("Processo nº", "0000140-70.2026.5.09.0673"),
    t.field("Advogado(a) responsável", "João Furtado Guerini"),
    t.field("Vara / Tribunal", "6ª Vara do Trabalho de Londrina / TRT da 9ª Região - Paraná"),
    t.field("Parte Reclamada", "Tático Delta II Serviços LTDA"),  # trabalhista: "Reclamada"; cível: "Ré"
])

campos_valores = "\n          ".join([
    t.field("Valor total do acordo", "R$ 10.738,00", money=True),
    t.field("Quantidade de parcelas", "Dez parcelas"),  # por extenso; corrigir se o cadastro contar errado (ver skill, nota sobre Ricardo Jose Coelho)
])

campos_parcela = "\n          ".join([
    t.field("Valor da parcela", "R$ 1.534,00", money=True),
    t.field("Honorários advocatícios contratuais (30%)", "R$ 460,20", money=True),
    # Se houver retenção extra sobre base específica (ex. FGTS), acrescentar uma linha assim:
    # t.field("Honorários advocatícios contratuais (FGTS - 30%)", "R$ 285,71", money=True),
])

html = TEMPLATE.format(
    title="Repasse <Cliente> Parcela 7",
    data_doc="Vitória, 02 de dezembro de 2026",
    cliente="Nome Completo do Cliente",
    campos_processo=campos_processo,
    campos_valores=campos_valores,
    campos_parcela=campos_parcela,
    parcela_n="7ª (última)",  # incluir "(última)" só quando for de fato a última parcela
    parcela_valor="R$ 1.073,80",
    parcela_data="02/12/2026",
    pix="telefone/email/cpf da chave PIX",  # OU, se não houver PIX cadastrado: "Banco XXX - Nome do Banco | Agência 0000 | Conta 00000-0" (sem nenhuma ressalva sobre a ausência de PIX)
    f_light=t.b64("Light"),
    f_roman=t.b64("Roman"),
    f_medium=t.b64("Medium"),
    f_bold=t.b64("Bold"),
    assinatura=open("signature.b64").read(),
)

with open("repasse_exemplo.html", "w", encoding="utf-8") as f:
    f.write(html)
print("done", len(html))
