import json, os, shutil
P = '/tmp/p04/firma'
M = '/mnt/project-files/posts/2026-11-06-scrap-finep-mineral/midia'
E = '/tmp/p25/clips'
mine = ['m45821', 'm45822', 'm45905', 'm46294', 'm48993', 'm48994', 'm49191']
ele = ['m16199', 'm30219', 'm28351', 'm25181', 'm17318', 'm14595']
for k in mine: shutil.copy(f'{M}/{k}.mp4', f'{P}/midia/{k}.mp4')
for k in ele: shutil.copy(f'{E}/{k}.mp4', f'{P}/midia/{k}.mp4')
C = 'Vídeo: Mixkit · licença gratuita Mixkit'
def f(ids): return [{'arquivo': f'midia/{i}.mp4', 'inicio': 1.0, 'credito': C} for i in ids]
cenas = [
 {'tipo': 'fala', 'narra': 'A expansão da mineração no Nordeste esbarra na falta de capacidade da rede elétrica. Um levantamento do setor projeta 19,2 bilhões de dólares em investimentos na Bahia, no Ceará, no Piauí e no Maranhão até o fim da década.',
  'destaques': [{'kicker': 'investimentos previstos', 'texto': 'US$ 19,2 bi', 'na': 'dólares', 'dur': 2.4}],
  'fundo': f(['m45821', 'm16199', 'm48993', 'm30219', 'm45905', 'm28351', 'm46294', 'm25181', 'm49191', 'm17318'])},
 {'tipo': 'fala', 'narra': 'O valor equivale a cerca de um quarto de todo o investimento previsto para a mineração no país. Mas os reforços de transmissão recomendados pela EPE para os polos de Pecém e Parnaíba só entram em operação a partir de 2032, cerca de dois anos depois.',
  'destaques': [{'kicker': 'reforços de transmissão', 'texto': 'a partir de 2032', 'na': 'operação', 'dur': 2.4}],
  'fundo': f(['m14595', 'm30219', 'm45822', 'm28351', 'm48994', 'm16199', 'm45905', 'm17318', 'm46294', 'm25181'])},
 {'tipo': 'fala', 'narra': 'Para se conectar à Rede Básica, o empreendimento pede acesso ao ONS, que avalia a margem de escoamento no ponto de conexão. Pedidos de projetos de hidrogênio verde no Ceará e no Piauí foram negados recentemente por falta de capacidade da rede.',
  'fundo': f(['m28351', 'm49191', 'm25181', 'm48993', 'm17318', 'm45821', 'm16199', 'm14595', 'm30219', 'm45822'])},
 {'tipo': 'fim', 'narra': 'Marques e Serra, Sociedade de Advogados. Siga para acompanhar o setor.', 'cta': 'Siga para acompanhar o setor', 'dur': 3.5}]
j = {'tema': 'escuro', 'tag': 'Mineração', 'narracao': {'voz': 'daniel', 'vel': 1.0}, 'corte': 1.5, 'cortina': False, 'sfx': False,
     'fonte': 'Fonte: levantamento do IBRAM e estudos de transmissão da EPE, via Cenário Energia (3/12/2026). Vídeos: Mixkit (licença gratuita).',
     'cenas': cenas}
json.dump(j, open(P + '/reel2-fala.json', 'w'), ensure_ascii=False, indent=1)
