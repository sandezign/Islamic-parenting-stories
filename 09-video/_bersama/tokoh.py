# tokoh ilustrasi. Titik asal = kaki, menghadap kamera kecuali disebut lain.
KUL,KULG,RB='#C98F62','#A97148','#33211A'
nama_=lambda x,y,t,sz=44:f'<text class="s" x="{x}" y="{y}" font-size="{sz}" fill="{INK}" text-anchor="middle" stroke="{CREAM}" stroke-width="10" stroke-linejoin="round" paint-order="stroke">{t}</text>'
garis=lambda d,c,w:f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def sorban(y,c,g,ekor=0):
    o=path(f'M-92,{y-8} Q-104,{y-92} -30,{y-112} Q50,{y-126} 88,{y-66} Q104,{y-30} 92,{y-6} Q0,{y+18} -92,{y-8} Z',c)
    o+=garis(f'M-86,{y-34} Q-10,{y-30} 70,{y-84}',g,8)+garis(f'M-70,{y-74} Q0,{y-70} 40,{y-112}',g,7)+garis(f'M-60,{y-6} Q30,{y-6} 92,{y-44}',g,7)
    if ekor:o+=path(f'M34,{y-10} Q66,{y+40} 56,{y+118} L24,{y+112} Q30,{y+46} 6,{y-2} Z',c)+garis(f'M38,{y+10} Q50,{y+50} 42,{y+104}',g,6)
    return o
def belakang(x,y,s,j,jg,sb=('#FFF3D6','#DCC7A2'),duduk=0,peci=None,miring=0):
    h=-385 if duduk else -500
    if duduk: g=el(0,4,190,20,INK,.22)+path('M-178,0 Q-186,-206 -94,-296 Q0,-340 94,-296 Q186,-206 178,0 Q0,22 -178,0 Z',j)+path('M58,-312 Q186,-230 178,0 Q140,10 96,13 Q128,-190 58,-312 Z',jg)+garis('M-20,-292 Q-44,-150 -30,-6',jg,6)
    else: g=el(0,4,140,18,INK,.22)+path('M-60,-10 h44 v18 h-52 Z M16,-10 h44 l8,18 h-52 Z','#7F5029')+path('M-128,-14 Q-146,-300 -92,-402 Q0,-452 92,-402 Q146,-300 128,-14 Q0,10 -128,-14 Z',j)+path('M60,-420 Q146,-330 128,-14 Q104,-6 78,-4 Q104,-250 60,-420 Z',jg)+garis('M-22,-400 Q-40,-220 -28,-20',jg,6)
    g+=path(f'M-30,{h+50} H30 V{h+110} H-30 Z',KULG)
    kp=el(-88,h+10,15,22,KUL)+el(88,h+10,15,22,KULG)+el(0,h,86,92,KUL)
    if peci: kp+=path(f'M-84,{h+18} Q-70,{h+62} 0,{h+66} Q70,{h+62} 84,{h+18} L88,{h-30} H-88 Z',RB)+path(f'M-88,{h-14} Q-92,{h-100} 0,{h-106} Q92,{h-100} 88,{h-14} Q0,{h+8} -88,{h-14} Z',peci[0])+path(f'M40,{h-100} Q92,{h-84} 88,{h-14} Q70,{h-8} 52,{h-5} Q70,{h-60} 40,{h-100} Z',peci[1])
    else: kp+=path(f'M-82,{h+8} Q-70,{h+58} 0,{h+62} Q70,{h+58} 82,{h+8} Z',RB)+sorban(h+6,*sb,1)
    return f'<g transform="translate({x} {y}) scale({s})">{g}<g transform="rotate({miring} 0 {h+60})">{kp}</g></g>'
JB=[('#7E9A5B','#637D44'),('#B5654A','#944E37'),('#4F7F95','#3B667B'),('#C49A4A','#A37D35'),('#83577C','#68425F')]
SB=[('#FFF3D6','#DCC7A2'),('#F1DFC0','#CDB58C'),('#FBEBD0','#D8BF97')]
def kelompok(x,y,s):  # para sahabat duduk, dari belakang
    d=[(-330,-70,.82,0),(0,-100,.82,1),(330,-70,.82,2),(-175,40,1,3),(180,46,1,4)]
    return f'<g transform="translate({x} {y}) scale({s})">'+''.join(belakang(a,b,k,*JB[i],SB[i%3],1) for a,b,k,i in d)+'</g>'
JL,JLG='#3B7A86','#2A5F6A'
def lelaki(x,y,s,pose='diam',raut='tenang',potong=0):
    L=lambda a,b,c:garis(a,b,c);g=el(0,4,140,18,INK,.22) if not potong else ''
    if not potong:g+=path('M-64,-12 h46 v20 h-56 Z M18,-12 h46 l10,20 h-56 Z','#7F5029')
    tb=path('M-124,-14 Q-140,-290 -92,-398 Q0,-446 92,-398 Q140,-290 124,-14 Q0,10 -124,-14 Z',JL)+path('M58,-416 Q140,-320 124,-14 Q100,-6 76,-4 Q100,-250 58,-416 Z',JLG)+path('M-34,-420 L0,-330 L34,-420 Z','#F6E3BE')+path('M-128,-232 Q0,-204 130,-232 L128,-190 Q0,-162 -128,-190 Z','#F2C879')+path('M-70,-186 Q-84,-120 -66,-70 L-36,-76 Q-46,-126 -36,-180 Z','#DDAE57')
    tg=lambda a,b:el(a,b,27,25,KUL)
    A={'diam':(L('M-96,-362 Q-150,-280 -126,-196',JL,58)+tg(-122,-170),L('M96,-362 Q150,-280 126,-196',JLG,58)+tg(122,-170)),
     'jalan':(L('M-96,-362 Q-156,-290 -150,-210',JL,58)+tg(-150,-182),garis('M176,-470 L150,10','#8A5B34',15)+L('M96,-362 Q170,-330 168,-262',JLG,58)+tg(166,-240)),
     'peduli':(L('M-96,-362 Q-150,-270 -60,-262',JL,58)+tg(-28,-268),L('M96,-362 Q176,-310 196,-236',JLG,58)+tg(202,-208)),
     'minum':(L('M-96,-362 Q-170,-380 -70,-446',JL,56)+tg(-34,-446),L('M96,-362 Q170,-380 70,-446',JLG,56)+tg(34,-446)),
     'isi':(L('M-96,-362 Q-160,-290 -96,-236',JL,58)+tg(-66,-226),L('M96,-362 Q170,-250 150,-130',JLG,58)+tg(146,-104)),
     'panjat':(L('M-92,-372 Q-176,-440 -186,-570',JL,58)+tg(-188,-602),L('M92,-372 Q176,-400 190,-480',JLG,58)+tg(192,-512)),
     'tuang':(L('M-96,-362 Q-150,-280 -126,-196',JL,58)+tg(-122,-170),L('M96,-362 Q190,-330 250,-262',JLG,58)+tg(272,-244))}[pose]
    h=-500;mt={'haus':garis('M-46,-512 q14,9 28,0 M18,-512 q14,9 28,0',RB,8),'senang':garis('M-46,-504 q14,-17 28,0 M18,-504 q14,-17 28,0',RB,8)}.get(raut,el(-32,-508,8.5,11,RB)+el(32,-508,8.5,11,RB)+el(-29,-512,3,3.5,'#fff')+el(35,-512,3,3.5,'#fff'))
    al={'peduli':garis('M-52,-530 Q-34,-546 -18,-542 M18,-542 Q34,-546 52,-530',RB,7),'haus':garis('M-52,-532 Q-34,-540 -18,-546 M18,-546 Q34,-540 52,-532',RB,7)}.get(raut,garis('M-50,-538 Q-34,-546 -18,-540 M18,-540 Q34,-546 50,-538',RB,7))
    ml={'haus':el(0,-455,13,10,'#8C3F35'),'senang':path('M-24,-464 Q0,-432 24,-464 Q0,-456 -24,-464 Z','#8C3F35')}.get(raut,garis('M-17,-462 Q0,-448 17,-462' if raut!='peduli' else 'M-13,-456 Q0,-460 13,-456','#8C3F35',7))
    kp=el(-86,-496,15,21,KUL)+el(86,-496,15,21,KULG)+el(0,-500,86,94,KUL)+path('M-86,-500 Q-84,-396 0,-392 Q84,-396 86,-500 Q74,-478 56,-478 Q0,-494 -56,-478 Q-74,-478 -86,-500 Z',RB)+el(0,-458,36,20,KUL)+ml+el(0,-486,11,9,KULG)+el(-52,-484,14,9,'#E29A78',.65)+el(52,-484,14,9,'#E29A78',.65)+mt+al+sorban(-546,'#FFF3D6','#DCC7A2')
    if raut=='haus':kp+=tetes(104,-560,.55)+tetes(-108,-520,.45)
    o=tb+kp+A[0]+A[1] if pose in('minum','peduli') else A[0]+A[1]+tb+kp if pose=='panjat' else tb+A[0]+A[1]+kp
    if pose=='panjat':o+=f'<g transform="translate(-4 -208) scale(.92)">{sepatu(0,0,1,1)}</g>'+garis('M-30,-452 Q0,-440 26,-452','#8C3F35',8)
    if pose=='tuang':o+=f'<g transform="translate(318 -176) rotate(122) scale(.74)">{sepatu(0,0,1,1)}</g>'+tg(272,-244)
    return f'<g transform="translate({x} {y}) scale({s})">{g}{o}</g>'
