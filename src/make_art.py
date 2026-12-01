from lxml import etree as E
from pathlib import Path
import re,copy
src=Path(__file__).resolve().parent/'1st_model_b.svg'; root=E.parse(str(src)).getroot(); ns='http://www.w3.org/2000/svg'; Q=lambda x:'{'+ns+'}'+x
old=list(root); style=old[0]; n,a,b,scope,pip=old[1],old[2],old[3],old[8],old[9]
for child in old[4:8]: b.append(child)
# Preserve original geometry and remove Illustrator's old detached cable.
root.remove(old[10]);root.set('id','prepArtwork');root.set('viewBox','-5 -12 765 250');root.set('role','img');root.set('aria-label','Illustrative pyramidal morphology with two afferent inputs and a somatic patch pipette connected through a headstage to a live voltage monitor');root.attrib.pop('style',None)
for e in root.iter():
 if 'class' in e.attrib:e.set('class',re.sub(r'\bst(\d+)\b',r'artst\1',e.get('class')))
style.text=re.sub(r'\.st(\d+)',r'.artst\1',style.text)
# Preserve subtle shading within the original vector morphology, but remove baked-in excitation colours.
colors=['#42677a','#345467','#638d9a','#527889','#2a4356','#79a9a9','#9cc9bb','#d8eee4','#b9daca','#3d5c6e']
for i,c in enumerate(colors):style.text=re.sub(r'(\.artst'+str(i)+r'\{fill:)#[0-9A-Fa-f]{6}',r'\g<1>'+c,style.text)
for g,k,col in [(a,'A','#8dcfff'),(b,'B','#d2b2f3')]:
 g.set('id','artPath'+k); g.set('class','art-afferent');
 for e in g.iter():
  if E.QName(e).localname in ('path','polygon','circle'):
   e.attrib.pop('class',None); e.set('fill',col);e.set('opacity','0.78' if E.QName(e).localname!='circle' else '1')
   if E.QName(e).localname=='circle':e.set('class','art-bouton');e.set('stroke','#0d1924');e.set('stroke-width','.65')
n.set('id','artNeuron'); scope.set('id','artInstrument');pip.set('id','artPipette')
def add(parent,tag,**attrs):
 e=E.SubElement(parent,Q(tag),{k.replace('_','-'):str(v) for k,v in attrs.items()});return e
# Explicit cable with headstage and live readout, preserving supplied pipette and scope.
defs=E.Element(Q('defs'));root.insert(1,defs)
for k,c in [('A','#8dcfff'),('B','#d2b2f3'),('Post','#91f3c7')]:
 grad=add(defs,'radialGradient',id='artHalo'+k);add(grad,'stop',offset='0%',stop_color=c,stop_opacity='.9');add(grad,'stop',offset='35%',stop_color=c,stop_opacity='.42');add(grad,'stop',offset='100%',stop_color=c,stop_opacity='0')
clip=add(defs,'clipPath',id='artScreenClip');add(clip,'rect',x=538,y=104,width=115,height=61,rx=2)
# Add glow circles directly at original boutons, never modify circle radius.
for g,k in [(a,'A'),(b,'B')]:
 halo=E.Element(Q('g'),id='artGlow'+k,opacity='0',attrib={'pointer-events':'none'});root.insert(list(root).index(g)+1,halo)
 for e in g.iter(Q('circle')):add(halo,'circle',cx=e.get('cx'),cy=e.get('cy'),r=9.5,fill='url(#artHalo'+k+')')
 # white/cyan cores remain visible above halo via original source circles
post=add(root,'g',id='artGlowPost',opacity='0',pointer_events='none');add(post,'ellipse',cx=342,cy=129,rx=30,ry=18,fill='url(#artHaloPost)')
# Route signal from original headstage output to an explicit instrument input.
wire=add(root,'g',id='artCable'); cable='M452 30 H472 C491 30 496 11 516 11 H590 Q619 11 619 39 V87';add(wire,'path',d=cable,fill='none',stroke='#08141e',stroke_width=5,stroke_linecap='round');add(wire,'path',d=cable,fill='none',stroke='#79b8ae',stroke_width=2.3,stroke_linecap='round');add(wire,'path',id='artCableSignal',d=cable,fill='none',stroke='#b9ffdf',stroke_width=3,opacity='0',stroke_linecap='round')
# Distinct short pipette-to-headstage conductor; connect the actual original pipette collar.
add(wire,'path',d='M396 39 L404 29 H426',fill='none',stroke='#08141e',stroke_width=4,stroke_linecap='round',stroke_linejoin='round');add(wire,'path',d='M396 39 L404 29 H426',fill='none',stroke='#b1c9cc',stroke_width=1.8,stroke_linecap='round',stroke_linejoin='round')
# box over original triangle retains connection but makes headstage recognisable
add(wire,'rect',x=425,y=23,width=30,height=14,rx=3,fill='#254351',stroke='#80a8b7',stroke_width=1);add(wire,'path',d='M431 27 L431 33 L440 30 Z M440 30 H451',stroke='#c3e6e8',fill='none',stroke_width=1.2)
add(wire,'rect',x=613,y=82,width=12,height=8,rx=2,fill='#9ab9bb',stroke='#d2e8e4',stroke_width='.7');add(wire,'circle',cx=619,cy=86,r=2,fill='#91f3c7')
# Cover baked-in waveform only, preserving frame/controls.
screen=add(root,'g',id='artLiveScreen');add(screen,'rect',x=538,y=104,width=115,height=61,rx=1,fill='#0a1a24');
for x in range(538,654,14):add(screen,'path',d=f'M{x} 104V165',stroke='#274553',stroke_width='.45')
for y in range(104,166,12):add(screen,'path',d=f'M538 {y}H653',stroke='#274553',stroke_width='.45')
add(screen,'path',id='artTrace',d='M538 155H653',fill='none',stroke='#91f3c7',stroke_width='.95',stroke_linejoin='round',clip_path='url(#artScreenClip)');
# Labels stay independent from illustration. Resting colours match scope palette.
labels=add(root,'g',font_family='Arial, sans-serif',font_size=9.2,font_weight=600)
for x,y,c,t in [(106,15,'#8dcfff','INPUT A'),(166,5,'#d2b2f3','INPUT B'),(400,15,'#d3e2e8','PATCH HEADSTAGE'),(536,26,'#91f3c7','Vm OUTPUT'),(633,79,'#abc0cb','Vm IN'),(362,165,'#abc0cb','SOMATIC PATCH')]:
 e=add(labels,'text',x=x,y=y,fill=c);e.text=t
add(labels,'path',d='M389 157 L351 128',stroke='#7899a5',stroke_width='.8',fill='none')
root.set('xmlns','http://www.w3.org/2000/svg') if not root.nsmap.get(None) else None
out=E.tostring(root,encoding='unicode',pretty_print=False);Path('preparation.svg').write_text(out)
