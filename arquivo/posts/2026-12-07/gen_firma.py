import json, os, shutil
P = '/tmp/p07/firma'
ids = ['m22856', 'm46977', 'm23112', 'm31536', 'm45923', 'm24632', 'm23115', 'm46503', 'm28362', 'm45926', 'm23222', 'm36897', 'm46755', 'm24047']
for k in ids: shutil.copy(f'/tmp/p27/firma/midia/{k}.mp4', f'{P}/midia/{k}.mp4')
C = 'Vídeo: Mixkit · licença gratuita Mixkit'
def f(sh, n=10):
    s = ids[sh:] + ids[:sh]
    return [{'arquivo': f'midia/{i}.mp4', 'inicio': 1.0, 'credito': C} for i in s[:n]]
cenas = [
 {'tipo': 'fala', 'narra': 'A área técnica do Cade recomendou a condenação de quatro grandes bancos por condutas contra uma concorrente digital no mercado de cartões de crédito.',
  'fundo': f(0)},
 {'tipo': 'fala', 'narra': 'Segundo a nota técnica, os bancos teriam dificultado ou imposto condições desfavoráveis ao débito automático da fatura do cartão da concorrente, para clientes com conta nesses bancos. As sete condutas apontadas teriam ocorrido entre 2015 e 2017, quando a concorrente se expandia.',
  'destaques': [{'kicker': 'condutas apontadas', 'texto': 'sete', 'na': 'sete', 'dur': 2.2}], 'fundo': f(4)},
 {'tipo': 'fala', 'narra': 'Para a área técnica, o objetivo seria proteger a posição dos bancos na emissão de cartões diante da entrada de um novo concorrente. Um quinto banco investigado teve recomendação de arquivamento.',
  'fundo': f(8)},
 {'tipo': 'fala', 'narra': 'A recomendação não é uma condenação definitiva. A decisão final cabe ao Tribunal Administrativo do Cade.',
  'destaques': [{'kicker': 'próximo passo', 'texto': 'Tribunal do Cade', 'na': 'Tribunal', 'dur': 2.2}], 'fundo': f(11, 6)},
 {'tipo': 'fim', 'narra': 'Marques e Serra, Sociedade de Advogados. Siga para acompanhar o setor.', 'cta': 'Siga para acompanhar o setor', 'dur': 3.5}]
j = {'tema': 'escuro', 'tag': 'Concorrencial', 'narracao': {'voz': 'daniel', 'vel': 1.0}, 'corte': 1.5, 'cortina': False, 'sfx': False,
     'fonte': 'Fonte: nota técnica da Superintendência-Geral do Cade (2/12/2026), via O Globo e Poder360. Vídeos: Mixkit (licença gratuita).',
     'cenas': cenas}
json.dump(j, open(P + '/reel2-fala.json', 'w'), ensure_ascii=False, indent=1)
