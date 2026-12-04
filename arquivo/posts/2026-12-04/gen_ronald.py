import json, os, shutil
P = '/tmp/p04/ronald'
os.makedirs(P + '/midia', exist_ok=True)
src = {'m16199': '/tmp/p25/clips', 'm21025': '/tmp/p25/clips', 'm28351': '/tmp/p25/clips', 'm14425': '/tmp/p25/clips',
       'm17318': '/tmp/p25/clips', 'm25181': '/tmp/p25/clips', 'm30219': '/tmp/p25/clips', 'm3655': '/tmp/p25/clips',
       'm23276': '/tmp/p26/ronald/midia', 'm23491': '/tmp/p26/ronald/midia', 'm46623': '/tmp/p26/ronald/midia',
       'm47094': '/tmp/p26/ronald/midia', 'm47097': '/tmp/p26/ronald/midia'}
for k, d in src.items():
    shutil.copy(f'{d}/{k}.mp4', f'{P}/midia/{k}.mp4')
C = 'Vídeo: Mixkit · licença gratuita Mixkit'
def f(ids): return [{'arquivo': f'midia/{i}.mp4', 'inicio': 1.0, 'credito': C} for i in ids]
cenas = [
 {'tipo': 'fala',
  'narra': 'Você pensa em colocar placa solar em casa? A associação do setor projeta que o mercado de energia solar vai diminuir mais de 30% no ano que vem.',
  'destaques': [{'kicker': 'projeção para o mercado solar', 'texto': 'queda de 30%', 'na': '30%', 'dur': 2.4}],
  'fundo': f(['m23276', 'm23491', 'm46623', 'm47094', 'm47097', 'm28351', 'm16199', 'm21025', 'm14425'])},
 {'tipo': 'fala',
  'narra': 'Entre os motivos estão os juros altos, a variação do dólar e os cortes na geração. Mesmo assim, a solar continua sendo a fonte que mais cresce no país, com quase 7 gigawatts novos, e cerca de 85% disso vem dos telhados e pequenos sistemas.',
  'destaques': [{'kicker': 'nova capacidade solar', 'texto': 'quase 7 GW', 'na': 'gigawatts', 'dur': 2.4}],
  'fundo': f(['m47094', 'm23491', 'm17318', 'm25181', 'm30219', 'm3655', 'm46623', 'm23276', 'm47097'])},
 {'tipo': 'fala',
  'narra': 'Já as baterias vão no caminho contrário. A projeção é de crescimento de quase 70%, chegando a 3,8 gigawatts de armazenamento. Conhece alguém que pensa em instalar placa solar? Marca essa pessoa aqui! E me segue para entender energia sem complicação.',
  'destaques': [{'kicker': 'armazenamento em baterias', 'texto': '+70%', 'na': '70%', 'dur': 2.2}],
  'fundo': f(['m21025', 'm28351', 'm16199', 'm14425', 'm47097', 'm46623', 'm23276', 'm23491', 'm17318', 'm25181'])},
 {'tipo': 'fim'}]
j = {'tema': 'escuro', 'tagCompleta': 'Ronald Serra · Energia explicada', 'narracao': {'voz': 'ronald'}, 'corte': 1.5,
     'cortina': False, 'sfx': False,
     'fonte': 'Fonte: projeções da Absolar para 2027, via pv magazine Brasil (3/12/2026). Vídeos: Mixkit (licença gratuita).',
     'cenas': cenas}
json.dump(j, open(P + '/reel2-fala.json', 'w'), ensure_ascii=False, indent=1)
