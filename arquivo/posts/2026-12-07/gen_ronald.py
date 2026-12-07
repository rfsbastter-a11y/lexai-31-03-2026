import json, os, shutil
P = '/tmp/p07/ronald'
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
  'narra': 'Você sabia que a sua conta de luz ajuda a pagar descontos para outras pessoas e empresas? Isso passa por um fundo chamado CDE, que neste ano tem orçamento de 52,7 bilhões de reais.',
  'destaques': [{'kicker': 'orçamento da CDE neste ano', 'texto': 'R$ 52,7 bi', 'na': 'bilhões', 'dur': 2.4}],
  'fundo': f(['m28351', 'm16199', 'm21025', 'm14425', 'm17318', 'm25181', 'm30219', 'm3655', 'm23276'])},
 {'tipo': 'fala',
  'narra': 'A partir do ano que vem, esse fundo passa a ter um limite. A Tarifa Social e o programa Luz para Todos continuam pagos sem limite. Os outros descontos ficam limitados ao valor do ano passado, corrigido pela inflação.',
  'destaques': [{'kicker': 'a partir do ano que vem', 'texto': 'teto na CDE', 'na': 'limite', 'dur': 2.4}],
  'fundo': f(['m14425', 'm17318', 'm25181', 'm30219', 'm3655', 'm28351', 'm16199', 'm21025', 'm23491'])},
 {'tipo': 'fala',
  'narra': 'Se a conta passar do limite, quem recebe esses outros descontos vai ganhar um pouco menos, na mesma proporção. A ANEEL ainda está definindo as regras. Conhece alguém que tem desconto na conta de luz? Marca essa pessoa aqui! E me segue para entender energia sem complicação.',
  'destaques': [],
  'fundo': f(['m23276', 'm46623', 'm47094', 'm47097', 'm23491', 'm21025', 'm28351', 'm16199', 'm25181', 'm30219'])},
 {'tipo': 'fim'}]
j = {'tema': 'escuro', 'tagCompleta': 'Ronald Serra · Energia explicada', 'narracao': {'voz': 'ronald'}, 'corte': 1.5,
     'cortina': False, 'sfx': False,
     'fonte': 'Fonte: Lei nº 15.269/2025 e Resolução Normativa ANEEL nº 1.176/2026, via MegaWhat (5/12/2026). Vídeos: Mixkit (licença gratuita).',
     'cenas': cenas}
json.dump(j, open(P + '/reel2-fala.json', 'w'), ensure_ascii=False, indent=1)
