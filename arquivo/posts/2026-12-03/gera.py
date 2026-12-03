import re
src = open('/mnt/project-files/posts/2026-10-22-ronald-infografico-presal/infografico.html').read()
fonts = ''.join(re.findall(r'@font-face\{[^}]+\}', src))

W = 960  # largura total da barra (Itaipu)
def bar(y, mw, fill, label, val, cls='bw'):
    w = max(W * mw / 14000, 6)
    s = f'<rect x="60" y="{y}" width="{w:.1f}" height="54" fill="{fill}"/>'
    tx = 60 + w + 16 if w < 600 else 80
    c = 'bt' if w >= 600 else 'ls2'
    s += f'<text x="{tx:.1f}" y="{y + 36}" class="{c}">{label} · {val}</text>'
    return s

B = (bar(520, 14000, '#2a3552', 'Itaipu', '14.000 MW')
     + bar(590, 2172.6, '#B8903F', 'Baterias (disponibilidade)', '2.173 MW')
     + bar(660, 1350, '#8fc3ee', 'Angra 2', '1.350 MW'))

html = f'''<html><head><meta charset="utf-8"><style>{fonts}
body{{margin:0}}
.t1{{font:80px Anton;fill:#fff;letter-spacing:1px}} .t2{{font:104px Anton;fill:#B8903F;letter-spacing:1px}}
.big{{font:96px Anton;fill:#fff}} .lab{{font:700 22px Inter;fill:#8fc3ee;letter-spacing:2px}}
.ls{{font:500 26px Inter;fill:#f1f3f7}} .ls2{{font:700 22px Inter;fill:#f1f3f7}} .hl{{font:34px Anton;fill:#B8903F}}
.src{{font:500 20px Inter;fill:#9aa3b5}} .sig{{font:700 22px Inter;fill:#B8903F}}
.bt{{font:700 22px Inter;fill:#fff}} .bd{{font:700 22px Inter;fill:#161C2B}} .mid{{font:60px Anton;fill:#fff}}
</style></head><body><svg width="1080" height="1350" viewBox="0 0 1080 1350" xmlns="http://www.w3.org/2000/svg">
<rect width="1080" height="1350" fill="#161C2B"/>
<text x="540" y="115" class="t1" text-anchor="middle">QUANTO É 2,17 GW</text>
<text x="540" y="222" class="t2" text-anchor="middle">DE BATERIAS?</text>
<line x1="60" x2="1020" y1="270" y2="270" stroke="#B8903F" stroke-width="3"/>

<text x="60" y="325" class="lab">POTÊNCIA CONTRATADA NO 1º LEILÃO DE BATERIAS</text>
<text x="60" y="440" class="big">2,17 GW</text>
<text x="60" y="490" class="ls">em 69 projetos, R$ 14,9 bilhões em investimentos</text>
{B}
<text x="1020" y="770" class="hl" text-anchor="end">≈ 1,6 ANGRA 2 · ≈ 15% DE ITAIPU</text>

<line x1="60" x2="1020" y1="805" y2="805" stroke="#ffffff" stroke-opacity=".18"/>
<text x="60" y="860" class="lab">PREÇO POR MW AO ANO</text>
<rect x="60" y="885" width="960" height="56" fill="#2a3552"/>
<text x="80" y="922" class="bt">Teto do leilão: R$ 1,76 milhão</text>
<rect x="60" y="955" width="446" height="56" fill="#B8903F"/>
<text x="80" y="992" class="bd">Preço médio: R$ 817 mil</text>
<text x="1020" y="1000" class="mid" text-anchor="end">−53,58%</text>

<line x1="60" x2="1020" y1="1045" y2="1045" stroke="#ffffff" stroke-opacity=".18"/>
<text x="60" y="1100" class="lab">QUASE 10 HORAS DE DISPUTA</text>
<text x="60" y="1150" class="ls">Foram 9h52 de leilão, contando a suspensão pela manhã. Entrega</text>
<text x="60" y="1186" class="ls">a partir de agosto de 2028, em contratos de 15 anos.</text>

<text x="60" y="1240" class="src">Baterias entregam a potência por até 4 horas por ciclo; Itaipu e Angra 2 geram continuamente.</text>
<text x="60" y="1266" class="src">Fontes: CCEE, via MegaWhat e Valor (2/12/2026). Potência instalada: Itaipu e Angra 2.</text>
<text x="60" y="1325" class="sig">Ronald Serra · energia sem complicação</text>
</svg></body></html>'''
open('/tmp/p03/info/infografico.html', 'w').write(html)
