# -*- coding: utf-8 -*-
import sys

def b64(name):
    with open(f'font_{name}.b64') as f:
        return f.read()

TEMPLATE = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>{title}</title>
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@300;400;500;600;700&display=swap" rel="stylesheet" />
<style>
  @font-face {{ font-family:"Neue Haas Grotesk Display Pro"; font-weight:300; font-style:normal; src:url(data:font/ttf;base64,{f_light}) format("truetype"); }}
  @font-face {{ font-family:"Neue Haas Grotesk Display Pro"; font-weight:400; font-style:normal; src:url(data:font/ttf;base64,{f_roman}) format("truetype"); }}
  @font-face {{ font-family:"Neue Haas Grotesk Display Pro"; font-weight:500; font-style:normal; src:url(data:font/ttf;base64,{f_medium}) format("truetype"); }}
  @font-face {{ font-family:"Neue Haas Grotesk Display Pro"; font-weight:600 700; font-style:normal; src:url(data:font/ttf;base64,{f_bold}) format("truetype"); }}
  :root{{
    --brand:#1C3589; --brand-2:#0B1640; --sky:#D6EFFD; --gold:#F2D27A;
    --bg:#F4F3ED; --surface:#FFFFFF; --surface-2:#EFEDE5; --line:#E2DFD4; --line-2:#CFCBBD;
    --fg:#1D1D1B; --muted:#5C5C57; --faint:#97958B; --ok:#2E7A55; --bad:#B33A3A;
    --text:"Neue Haas Grotesk Display Pro","Neue Haas Grotesk Display","neue-haas-grotesk-display","Helvetica Neue","Inter Tight",Helvetica,Arial,sans-serif;
    --r-lg:28px; --r-md:16px; --r-sm:8px;
    --shadow:0 1px 2px rgba(11,22,64,.05),0 18px 40px -22px rgba(11,22,64,.35);
  }}
  * {{ box-sizing:border-box; margin:0; padding:0; }}
  body {{
    font-family:var(--text); font-size:13.5px; font-weight:400; line-height:1.45;
    background:var(--bg); color:var(--fg); padding:18px 20px;
    -webkit-font-smoothing:antialiased; font-variant-numeric:tabular-nums;
    letter-spacing:.005em; word-spacing:.14em;
  }}
  .container {{ max-width:800px; margin:0 auto 12px; background:var(--surface); border-radius:var(--r-lg); box-shadow:var(--shadow); overflow:hidden; }}
  .header {{
    background:linear-gradient(180deg,#1C3589 0%,#14286c 100%); color:var(--bg);
    padding:18px 32px 16px; display:flex; align-items:flex-end; justify-content:space-between; gap:24px;
  }}
  .header .mark {{ font-size:38px; line-height:.78; font-weight:600; letter-spacing:-.045em; flex-shrink:0; }}
  .header .titulo {{ text-align:right; }}
  .header .area {{ font-size:11px; color:#B9C2E0; margin-bottom:4px; }}
  .header h1 {{ font-size:19px; line-height:1.1; font-weight:700; letter-spacing:-.03em; color:var(--bg); text-wrap:balance; word-spacing:.1em; }}
  .header h1::after {{ content:"."; color:var(--gold); }}
  .body {{ padding:18px 32px 4px; }}
  .date {{ text-align:right; color:var(--muted); font-size:12px; margin-bottom:10px; }}
  .greet {{ font-size:13px; line-height:1.5; margin:0 0 12px; }}
  .greet b {{ font-weight:600; }}
  .section {{ margin-bottom:14px; }}
  .section-title {{ font-size:14px; font-weight:600; letter-spacing:-.02em; word-spacing:.1em; color:var(--brand); padding-bottom:5px; border-bottom:1px solid var(--line-2); margin-bottom:9px; }}
  .field-grid {{ display:grid; grid-template-columns:repeat(2,1fr); border:1px solid var(--line); border-radius:var(--r-md); overflow:hidden; }}
  .field {{ padding:8px 14px; border-right:1px solid var(--line); border-bottom:1px solid var(--line); background:var(--surface); }}
  .field:nth-child(2n+1) {{ background:var(--bg); }}
  .field:nth-last-child(-n+2) {{ border-bottom:0; }}
  .field:nth-child(2n) {{ border-right:0; }}
  .field label {{ display:block; font-size:11px; font-weight:400; color:var(--muted); margin-bottom:2px; }}
  .field .value {{ font-size:13px; font-weight:500; color:var(--fg); padding:1px 0; }}
  .field .value.money {{ color:var(--ok); font-weight:600; font-size:14px; }}
  table.dados {{ width:100%; border-collapse:separate; border-spacing:0; border:1px solid var(--line); border-radius:var(--r-md); overflow:hidden; }}
  table.dados th {{ background:var(--surface-2); color:var(--muted); font-size:11.5px; font-weight:500; padding:8px 10px; text-align:center; border-bottom:1px solid var(--line-2); }}
  table.dados td {{ padding:9px 10px; font-size:13px; text-align:center; }}
  table.dados tr.total td {{ padding:10px 10px; font-size:14px; font-weight:700; background:var(--brand); color:var(--bg); }}
  .card-info {{ background:var(--sky); border-left:4px solid var(--brand); border-radius:var(--r-md); padding:10px 18px 12px; margin-top:12px; break-inside:avoid; page-break-inside:avoid; }}
  .card-info h3 {{ font-size:13px; font-weight:600; letter-spacing:-.01em; color:var(--brand); margin-bottom:4px; }}
  .card-info p {{ font-size:13px; line-height:1.4; color:var(--fg); }}
  .sign {{ text-align:center; margin:14px 0 4px; break-inside:avoid; page-break-inside:avoid; }}
  .sign img.assinatura {{ display:block; height:48px; margin:4px auto -8px; }}
  .sign .line {{ border-top:1px solid var(--fg); width:220px; margin:0 auto 4px; }}
  .sign b {{ font-size:13px; }}
  .sign small {{ display:block; color:var(--muted); font-size:11.5px; }}
  .footer {{ padding:8px 32px 12px; font-size:10px; color:var(--faint); border-top:1px solid var(--line); display:flex; justify-content:space-between; gap:12px; flex-wrap:wrap; letter-spacing:.02em; }}
  @media print {{
    @page {{ size:A4; margin:8mm; }}
    body {{ background:#fff; padding:0; }}
    .container {{ box-shadow:none; max-width:100%; border-radius:0; margin-bottom:0; }}
  }}
</style>
</head>
<body>
  <div class="container">
    <div class="header">
      <div class="mark" aria-label="fg.">fg.</div>
      <div class="titulo">
        <div class="area">Controladoria Jurídica e Financeira</div>
        <h1>Comunicado de Repasse de Valores</h1>
      </div>
    </div>

    <div class="body">
      <div class="date">{data_doc}</div>
      <p class="greet">Prezado(a) <b>{cliente}</b>,</p>
      <p class="greet">Comunicamos que os valores decorrentes do seu processo judicial foram apurados e estão sendo repassados conforme o demonstrativo abaixo.</p>

      <div class="section">
        <div class="section-title">1. Dados do Processo</div>
        <div class="field-grid">
          {campos_processo}
        </div>
      </div>

      <div class="section">
        <div class="section-title">2. Valores do Acordo</div>
        <div class="field-grid">
          {campos_valores}
        </div>
      </div>

      <div class="section">
        <div class="section-title">3. Repasse desta Parcela</div>
        <div class="field-grid" style="margin-bottom:12px">
          {campos_parcela}
        </div>
        <table class="dados">
          <thead><tr><th>Parcela</th><th>Valor Repassado</th><th>Data do Repasse</th></tr></thead>
          <tbody>
            <tr class="total"><td>{parcela_n}</td><td>{parcela_valor}</td><td>{parcela_data}</td></tr>
          </tbody>
        </table>
      </div>

      <div class="card-info">
        <h3>Dados Bancários / PIX</h3>
        <p>{pix}</p>
      </div>

      <div style="break-inside:avoid; page-break-inside:avoid;">
        <p class="greet" style="margin-top:12px">Permanecemos à disposição para qualquer esclarecimento e agradecemos a confiança depositada em nosso escritório.</p>
        <p class="greet" style="margin-bottom:0">Atenciosamente,</p>

        <div class="sign">
          <img class="assinatura" src="data:image/png;base64,{assinatura}" alt="Assinatura de João Furtado Guerini">
          <div class="line"></div>
          <b>João Furtado Guerini</b>
          <small>OAB/ES 30.079</small>
        </div>
      </div>
    </div>

    <div class="footer">
      <span>contato@furtadoguerini.com.br &middot; +55 11 97239-8858</span>
      <span>Rua Judith Maria Tovar Varejão, 390, Enseada do Suá, Vitória/ES, CEP 29.050-360</span>
    </div>
  </div>
</body>
</html>
"""

def field(label, value, money=False):
    cls = "value money" if money else "value"
    return f'<div class="field"><label>{label}</label><div class="{cls}">{value}</div></div>'

campos_processo = "\n          ".join([
    field("Processo nº", "0000140-70.2026.5.09.0673"),
    field("Advogado(a) responsável", "João Furtado Guerini"),
    field("Vara / Tribunal", "6ª Vara do Trabalho de Londrina / TRT da 9ª Região - Paraná"),
    field("Parte contrária", "Tático Delta II Serviços LTDA"),
])

campos_valores = "\n          ".join([
    field("Valor total do acordo", "R$ 10.738,00", money=True),
    field("Quantidade de parcelas", "Dez parcelas"),
])

campos_parcela = "\n          ".join([
    field("Valor da parcela", "R$ 1.534,00", money=True),
    field("Honorários advocatícios contratuais", "R$ 460,20 (30%)", money=True),
])

html = TEMPLATE.format(
    title="Repasse Terezinha Parcela 7",
    data_doc="Vitória, 02 de dezembro de 2026",
    cliente="Terezinha Ferreira de Souza",
    campos_processo=campos_processo,
    campos_valores=campos_valores,
    campos_parcela=campos_parcela,
    parcela_n="7ª",
    parcela_valor="R$ 1.073,80",
    parcela_data="02/12/2026",
    pix="terezinhaferreiradesouza768@gmail.com",
    f_light=b64("Light"),
    f_roman=b64("Roman"),
    f_medium=b64("Medium"),
    f_bold=b64("Bold"),
    assinatura=open("signature.b64").read(),
)

with open("repasse_terezinha.html", "w", encoding="utf-8") as f:
    f.write(html)
print("done", len(html))
