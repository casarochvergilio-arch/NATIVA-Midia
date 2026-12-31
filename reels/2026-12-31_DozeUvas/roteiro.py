UVA = '''<svg class="uv" viewBox="-250 -170 500 600" style="width:.96em;height:1.15em;display:block"><path d="M0 -50 Q10 -100 -6 -150" fill="none" stroke="#8a5a34" stroke-width="20" stroke-linecap="round"/><path d="M4 -90 Q70 -165 165 -115 Q115 -40 4 -90 Z" fill="#5E9A4B" stroke="#1d2636" stroke-width="8" stroke-linejoin="round"/><g transform="translate(-168 0)"><circle r="62" fill="#A6CF6A" stroke="#1d2636" stroke-width="8"/><path d="M-34 -20 Q-26 -39 -6 -42" stroke="#E9F5CF" stroke-width="10" fill="none" stroke-linecap="round"/></g><g transform="translate(-56 -10)"><circle r="62" fill="#A6CF6A" stroke="#1d2636" stroke-width="8"/><path d="M-34 -20 Q-26 -39 -6 -42" stroke="#E9F5CF" stroke-width="10" fill="none" stroke-linecap="round"/></g><g transform="translate(56 -10)"><circle r="62" fill="#A6CF6A" stroke="#1d2636" stroke-width="8"/><path d="M-34 -20 Q-26 -39 -6 -42" stroke="#E9F5CF" stroke-width="10" fill="none" stroke-linecap="round"/></g><g transform="translate(168 0)"><circle r="62" fill="#A6CF6A" stroke="#1d2636" stroke-width="8"/><path d="M-34 -20 Q-26 -39 -6 -42" stroke="#E9F5CF" stroke-width="10" fill="none" stroke-linecap="round"/></g><g transform="translate(-112 92)"><circle r="62" fill="#A6CF6A" stroke="#1d2636" stroke-width="8"/><path d="M-34 -20 Q-26 -39 -6 -42" stroke="#E9F5CF" stroke-width="10" fill="none" stroke-linecap="round"/></g><g transform="translate(0 84)"><circle r="62" fill="#A6CF6A" stroke="#1d2636" stroke-width="8"/><path d="M-34 -20 Q-26 -39 -6 -42" stroke="#E9F5CF" stroke-width="10" fill="none" stroke-linecap="round"/></g><g transform="translate(112 92)"><circle r="62" fill="#A6CF6A" stroke="#1d2636" stroke-width="8"/><path d="M-34 -20 Q-26 -39 -6 -42" stroke="#E9F5CF" stroke-width="10" fill="none" stroke-linecap="round"/></g><g transform="translate(-56 184)"><circle r="62" fill="#A6CF6A" stroke="#1d2636" stroke-width="8"/><path d="M-34 -20 Q-26 -39 -6 -42" stroke="#E9F5CF" stroke-width="10" fill="none" stroke-linecap="round"/></g><g transform="translate(56 184)"><circle r="62" fill="#A6CF6A" stroke="#1d2636" stroke-width="8"/><path d="M-34 -20 Q-26 -39 -6 -42" stroke="#E9F5CF" stroke-width="10" fill="none" stroke-linecap="round"/></g><g transform="translate(-56 270)"><circle r="62" fill="#A6CF6A" stroke="#1d2636" stroke-width="8"/><path d="M-34 -20 Q-26 -39 -6 -42" stroke="#E9F5CF" stroke-width="10" fill="none" stroke-linecap="round"/></g><g transform="translate(56 270)"><circle r="62" fill="#A6CF6A" stroke="#1d2636" stroke-width="8"/><path d="M-34 -20 Q-26 -39 -6 -42" stroke="#E9F5CF" stroke-width="10" fill="none" stroke-linecap="round"/></g><g transform="translate(0 355)"><circle r="62" fill="#A6CF6A" stroke="#1d2636" stroke-width="8"/><path d="M-34 -20 Q-26 -39 -6 -42" stroke="#E9F5CF" stroke-width="10" fill="none" stroke-linecap="round"/></g></svg>'''
NOMES = ['uno', 'dos', 'tres', 'cuatro', 'cinco', 'seis', 'siete', 'ocho', 'nueve', 'diez', 'once', 'doce']
PASSO = 1.15
PV = 'provincias:'
TOQ = [f'@n{i+1}' for i in range(12)]
ROTEIRO = {
 'slug': 'DozeUvas', 'titulo': 'O desafio das 12 uvas', 'estilo': 'misto', 'vozes': 'M',
 'musica': {'tom': 'D', 'bpm': 118, 'prog': ['D', 'Bm', 'G', 'A'], 'ritmo': 'rumba', 'lead': 'vibes', 'acordes': 'pluck', 'estilo_acordes': 'arpejo',
            'baixo': 'sine', 'escala': [0, 2, 4, 7, 9], 'pad': False, 'seed': 311226, 'final': 'D', 'densidade': .4, 'lufs_sfx': -29},
 'mapas': {'es': {'bbox': [-10.5, 35.5, 4.8, 44.2], 'largura': 4200, 'estilo': 'noite', 'camadas': ['paises', 'provincias'], 'cidades': []}},
 'linhas': [
  {'id': 'a1', 'v': 'M', 't': 'Doze uvas em pouco mais de meio minuto. Você conseguiria?', 'pausa': .3},
  {'id': 'b1', 'v': 'M', 't': 'Hoje, na virada, milhões de espanhóis vão tentar. São [[las uvas de la suerte]]:', 'pausa': .1},
  {'id': 'b2', 'v': 'M', 't': 'uma a cada badalada da meia-noite, no relógio da [[Puerta del Sol]], em Madri.', 'pausa': .4},
  {'id': 'c1', 'v': 'M', 't': 'Mas cuidado com a pegadinha! Antes, o sino dá quatro toques duplos: [[los cuartos.]]', 'pausa': .2, 'gap': 1.9},
  {'id': 'c2', 'v': 'espF', 't': '¡Todavía no! ¡Son los cuartos!', 'pausa': .3},
  {'id': 'c3', 'v': 'M', 't': 'Ou seja: ainda não é para comer.', 'pausa': .4},
  {'id': 'd1', 'v': 'M', 't': 'Agora, sim! Conta comigo em espanhol, uma uva por badalada.', 'pausa': .3, 'gap': .45},
 ] + [{'id': f'n{i+1}', 'v': 'espF', 't': f'¡{w.capitalize()}!', 'passo': PASSO, 'semlegenda': True} for i, w in enumerate(NOMES)] + [
  {'id': 'e1', 'v': 'M', 't': 'Sobreviveu? Então, de boca cheia, diga:', 'pausa': .1},
  {'id': 'e2', 'v': 'espF', 't': '¡Feliz Año Nuevo!', 'pausa': .5},
  {'id': 'f1', 'v': 'M', 't': 'Até qual uva você chegou? Escreve o número em espanhol nos comentários.', 'pausa': .4},
  {'id': 'z', 'v': 'M', 't': 'Siga a Nativa! Aprenda. Explore. Descubra.', 'semlegenda': True},
 ],
 'mudo': [['@c1:quatro-0.1', '@e1-0.1']],
 'cenas': [
  {'tipo': 'gancho', 'de': '@a1-0.35', 'fundo': 'noite', 'chip': 'Nochevieja en España', 'chipCor': 'ouro', 'titulo': '12 uvas.<br><em>12 badaladas.</em>', 'icone': UVA, 'tIcone': '@a1-0.1', 'medY': 700,
   'extras': [{'html': 'Você <b>conseguiria?</b>', 'y': 1140, 't': '@a1:você'}]},
  {'tipo': 'mapa', 'de': '@b1', 'base': 'es', 'passos': [
     {'t': '@b1', 'foco': {'bbox': [-9.6, 35.9, 4.4, 43.9]}, 'folga': 1.05, 'dur': 1.6, 'zoomIni': .85,
      'titulo': {'chip': 'España', 'html': '<em class="pf">Nochevieja</em>', 't': '@b1:virada'},
      'cartoes': [{'ic': UVA, 'es': 'las uvas de la suerte', 'pt': 'as uvas da sorte', 't': '@b1:las uvas+0.2', 'x': 150, 'y': 1080}]},
     {'t': '@b2', 'foco': {'chaves': [PV + 'Madrid']}, 'folga': 1.6, 'dur': 1.8,
      'destaques': [{'chave': PV + 'Madrid', 't': '@b2+0.3'}],
      'rotulos': [{'texto': 'Puerta del Sol', 'lonlat': [-3.7035, 40.4169], 'cidade': True, 'classe': 'nm-cidade', 't': '@b2:puerta'}],
      'titulo': {'chip': 'Madrid', 'html': '<em class="pf">Puerta del Sol</em>', 't': '@b2:relógio'},
      'cartoes': [{'ic': '🔔', 'es': 'la campanada', 'pt': 'a badalada', 't': '@b2:badalada+0.1', 'x': 260, 'y': 1080}]}]},
  {'tipo': 'relogio', 'de': '@c1', 'chip': 'Cuidado!', 'titulo': '<em>los cuartos</em>', 'tTitulo': '@c1:los cuartos', 'y': 1040, 'esc': .92, 'min': -3, 'tBola': '@c1:antes',
   'toques': ['@c1>+0.2', '@c1>+0.47', '@c1>+0.7', '@c1>+0.97', '@c1>+1.2', '@c1>+1.47', '@c1>+1.7', '@c1>+1.97'],
   'sons': [['@c1>+0.2', 'cuarto'], ['@c1>+0.7', 'cuarto'], ['@c1>+1.2', 'cuarto'], ['@c1>+1.7', 'cuarto']],
   'extras': [{'cls': 'bubble l es', 'x': 60, 'html': '<b>¡Todavía no!</b>', 'y': 620, 't': '@c2', 'ate': '@d1'},
              {'cls': 'bubble r es', 'x': 560, 'html': '<b>¡Son los cuartos!</b>', 'y': 480, 't': '@c2:son', 'ate': '@d1'}]},
  {'tipo': 'uvas', 'de': '@d1', 'chip': 'Conta comigo', 'nota': '⏩ Treino acelerado. Ao vivo: <b>1 a cada 3 s</b>', 'toques': TOQ, 'nomes': NOMES, 'tFim': '@n12+0.7', 'notaY': 1330, 'tNota': '@d1>+0.15',
   'sons': [[t, 'campana'] for t in TOQ] + [['@n12+0.7', 'confete']]},
  {'tipo': 'gancho', 'de': '@e1-0.1', 'fundo': 'noite', 'chip': 'Medianoche', 'chipCor': 'ouro', 'titulo': '<em>¡Feliz Año<br>Nuevo!</em>', 'ts': ['@e1', '@e2'], 'icone': '🥳', 'tIcone': '@e1+0.1', 'medY': 740},
  {'tipo': 'gancho', 'de': '@f1', 'chip': 'Comenta aqui', 'titulo': 'Até qual uva<br><em>você chegou?</em>', 'icone': UVA, 'tIcone': '@f1+0.2', 'medY': 700,
   'extras': [{'html': '<b>¿Siete? ¿Diez? ¿Las doce?</b>', 'y': 1150, 't': '@f1:número'}]},
  {'tipo': 'cta', 'de': '@z', 'tw': ['@z:aprenda', '@z:explore', '@z:descubra']},
 ],
}
