import re as _re0
def slg(x):
    x=x.lower()
    for a,c in zip('áéíóúñ','aeioun'): x=x.replace(a,c)
    return _re0.sub(r'[^a-z0-9]+','-',x).strip('-')
import re

_lw=open('logo_white.svg').read()
def _logo(uid, compact=False, anim=False):
    s=_lw.replace('vfadew-0','vf-'+uid).replace('<svg ','<svg aria-hidden="true" focusable="false" ',1)
    if compact:
        s=re.sub(r'<linearGradient id="vf-[^"]+".*?</linearGradient><rect[^>]*/>','',s,flags=re.S)
        s=s.replace('d="M0,42 V42 A42,42 0 0 1 84,42 V100"','d="M0,100 V42 A42,42 0 0 1 84,42 V100"')
    if anim:
        i=[0]
        def f(m):
            i[0]+=1; return m.group(0).replace('<path ','<path pathLength="1" style="--d:%.2fs" '%(0.08*i[0]))
        s=re.sub(r'<path [^>]*/>',f,s)
    return s
XMARK='<svg aria-hidden="true" focusable="false" viewBox="-10 -10 124 120" fill="none" stroke="#00DF81" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"><path d="M0,0 L40,50 L0,100"/><path d="M104,0 L64,50 L104,100"/></svg>'
LOGO=_logo('a'); LOGOC=_logo('c',compact=True).replace('#F1F7F6','#021B1A').replace('#00DF81','#03624C'); LOGOR=_logo('r'); LOGOL=_logo('l',anim=True)

font=open('geist.txt').read(); mono='<svg viewBox="0 0 46 46" fill="none" stroke="currentColor" stroke-width="4.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M11 12 L20.5 23 L11 34"/><path d="M35 12 L25.5 23 L35 34"/></svg>'
TRI='<svg class="tri" viewBox="0 0 16 14" aria-hidden="true"><circle cx="4" cy="4" r="3"/><circle cx="12" cy="4" r="3"/><circle cx="12" cy="11" r="3"/></svg>'
# miniaturas de la estela
T=[(12,77,170,'Autónomos','Facturas solas · −3 h'),(26,85,170,'Pequeños negocios','Stock al día · −4 h'),(42,87,170,'Ecommerce','Envíos sin dudas · −6 h'),(58,87,170,'Startups','Todo en un panel · −7 h'),(72,81,170,'Despachos de abogados','Expedientes en orden · −6 h'),(80,66,170,'Gestorías','Documentos solos · −8 h'),(81,48,170,'Consultorías','Informes hechos · −5 h'),(81,30,170,'Nómadas digitales','Agenda en orden · −3 h'),(73,17,170,'Centros educativos','Matrículas solas · −6 h'),(59,8,170,'Hostelería y hoteles','Reservas confirmadas · −7 h')]
th=[]
for i,(x,y,w,a,b) in enumerate(T):
    st=f'left:{x}%;top:{y}%;width:min({w}px,{w/12:.1f}vw);height:min({w*0.5:.0f}px,{w*0.5/12:.1f}vw);transform:rotate({(-4+i*0.9):.1f}deg)'
    if a.startswith('v'):
        cls={'v':'','v2':' b','v3':' c'}[a]
        th.append(f'<div class="th v vid{cls}" data-x="{x}" data-y="{y}" data-r="{(-4+i*0.9):.1f}" style="{st}" aria-hidden="true"><div></div><div class="bd">{b}</div></div>')
    else:
        dur=['0:48','1:05','0:52','1:12','0:58','1:03','0:44','0:56','1:09','0:50'][i%10]
        vv=['',' b',' c'][i%3]
        th.append(f'<a class="th tv vid{vv}" href="#caso-{slg(a)}" data-case="{slg(a)}" data-i="{i}" data-x="{x}" data-y="{y}" data-r="{(-4+i*0.9):.1f}" style="{st}" aria-label="Caso {a}: {b}. Ver caso"><span class="tv-k">Caso</span><span class="tv-d">{dur}</span><span class="tv-p" aria-hidden="true"><svg viewBox="0 0 24 24" fill="#021B1A"><path d="M8 5 L19 12 L8 19 Z"/></svg></span><span class="tv-b"><b>{a}</b><i>{b}</i><em>Ver caso →</em></span><span class="tv-bar" aria-hidden="true"><u style="width:{18+i*7%50}%"></u></span></a>')
SLUG={'Tecnología propia':'tecnologia','Diagnóstico':'diagnostico','Web y presencia digital':'web','Contenido gestionado':'contenido','Soporte e infraestructura':'soporte','Software a medida':'software'}
def w(cls,scr,vid,chip,ia,big,t,sub):
    ds=f' data-screen="{scr}"' if scr else ''
    return f'<a class="w {cls}" href="#servicio-{SLUG[t]}"{ds}><div class="m vid {vid}" data-cur="Ver"><span class="chip{" ia" if ia else ""}">{chip}</span><span class="big">{big}</span></div><div class="cap"><div><b>{t}</b><span class="mono">{sub}</span></div>{TRI}</div></a>'
W1=w('full','04|Servicio destacado|Barrido al entrar · vídeo al pasar el ratón','', 'Vídeo IA',1,'Lo repetitivo,<br>solo.','Tecnología propia','Tus programas conectados, y son tuyos →')+ \
   w('','05|Servicios en pareja|Barrido · paralaje entre columnas','b','Grabado',0,'¿Qué sí<br>y qué no?','Diagnóstico','Gratis →')+ \
   w('r','','c','Vídeo IA',1,'Que te<br>encuentren','Web y presencia digital','03 · Una web que trabaja por ti →')
W2=w('','07|Más servicios|Barrido · línea con puntos','c','Grabado + IA',1,'Tú grabas','Contenido gestionado','04 · Nosotros hacemos el resto →').replace('<div class="m vid c" data-cur="Ver">','<div class="m vid c" data-cur="Ver" data-igen="Tú grabas, nosotros editamos con IA">',1)+ \
   w('r','','b','Grabado',0,'Sin<br>guerra','Soporte e infraestructura','05 · Equipos y sistemas al día →').replace('<div class="m vid b" data-cur="Ver">','<div class="m vid b" data-cur="Ver" data-faux>',1)+ \
   w('full','','','Vídeo IA',1,'Hecho a<br>tu medida','Software a medida','06 · Herramientas para tu forma de trabajar →').replace('data-cur="Ver">','data-cur="Ver" data-faux="medida">',1)
HUB=[('ia','Del equipo · artículo','¿Qué automatizar primero en una empresa pequeña?',''),('','Vídeo · grabado','Un lunes sin informe manual','b'),('ia','Del equipo · caso','Facturas que se envían solas al cerrar el pedido','c')]
hub=''.join(f'<a class="card" href="#articulo-{slg(t)}"><div><span class="tg {c}">{l}</span><b>{t}</b></div><span class="tb vid {v}" data-cur="Leer"></span></a>' for c,l,t,v in HUB)
S=[('Diagnóstico',['Mapa de tareas repetitivas','Horas que puedes recuperar','Qué sí y qué no automatizar','Plan por fases con precio cerrado']),
   ('Tecnología propia',['Correos y respuestas automáticas','Pedidos de la tienda al programa','Facturas y cobros','Informes que llegan solos','Agentes de IA para tareas concretas']),
   ('Web y presencia digital',['Diseño y desarrollo web','SEO local y en buscadores','Visibilidad en respuestas de IA','Formularios que alimentan tus sistemas']),
   ('Contenido gestionado',['Tú grabas, nosotros editamos','Piezas hechas con IA para redes','Guion y copy con tu tono','Calendario y publicación']),
   ('Soporte e infraestructura',['Equipos y cuentas al día','Copias de seguridad','Alguien a quien llamar','RGPD y AI Act en orden']),
   ('Software a medida',['Herramientas internas','Paneles de control','Integraciones entre programas','Apps para tu equipo'])]
vids=['','b','c','','b','c']
LINES={"Diagnóstico": "Dónde pierdes tiempo, con precio cerrado.", "Tecnología propia": "Tú la controlas, y es tuya.", "Web y presencia digital": "Que te encuentren, también en la IA.", "Contenido gestionado": "Tú grabas, nosotros hacemos el resto.", "Soporte e infraestructura": "Equipos y sistemas siempre al día.", "Software a medida": "Herramientas hechas a tu forma de trabajar."}
IMGK={"Diagnóstico": "soporte", "Tecnología propia": "consult", "Web y presencia digital": "", "Contenido gestionado": "arbora", "Soporte e infraestructura": "soporte", "Software a medida": "medida"}
svcs=''.join(f'<a class="cy-it" href="#servicio-{SLUG[t]}" data-t="{t}" data-n="{i+1:02d}"><span class="cy-m vid {vids[i]}" data-img="{IMGK[t]}"><span class="cy-no">{i+1:02d}</span><span class="cy-pp" aria-hidden="true"><svg viewBox="0 0 24 24" fill="#021B1A"><path d="M8 5 L19 12 L8 19 Z"/></svg></span></span><span class="cy-cap"><b>{t}</b><span>{LINES[t]}</span></span></a>' for i,(t,it) in enumerate(S))
V=[('Diseñamos para tu equipo','Cada decisión empieza por cómo trabaja de verdad tu gente, y la escucha va antes de la primera automatización.'),
   ('Lo explicamos sin jerga','Cara a cara, en persona o en una videollamada. Si no se entiende, no está bien hecho.'),
   ('Precio cerrado','Sabes lo que cuesta antes de empezar. Sin horas sorpresa ni facturas que crecen solas.'),
   ('Medimos lo recuperado','Cada mes ves cuántas horas ha devuelto la automatización. Si algo no rinde, se ajusta.'),
   ('Cumplimos desde el día uno','RGPD y AI Act forman parte del proyecto desde el principio, no un parche al final.')]
vals=''.join(f'<div><p class="mono">{a}</p><p class="t">{b}</p></div>' for a,b in V)
P=[('art ia','Del equipo · artículo','¿Qué automatizar primero en una empresa pequeña?','','ia'),
   ('vid','Vídeo · grabado','Un lunes sin informe manual','b',''),
   ('cas ia','Del equipo · caso','Facturas que se envían solas al cerrar el pedido','c','ia'),
   ('art','Artículo','RGPD y AI Act explicados para una pyme','',''),
   ('vid ia','Vídeo · hecho con IA','Así viaja un pedido de la tienda al programa','c','ia'),
   ('cas','Caso','Un hotel que dejó de confirmar reservas a mano','b',''),
   ('art ia','Del equipo · guía','Cinco señales de que tu equipo copia y pega demasiado','',"ia"),
   ('vid','Vídeo · grabado','Un día con el equipo de Zanovix','b','')]
posts=''.join(f'<a class="card" href="#articulo-{slg(t)}" data-k="{k}"><div><span class="tg {c}">{l}</span><b>{t}</b></div><span class="tb vid {v}" data-cur="{"Ver" if "vid" in k else "Leer"}"></span></a>' for k,l,t,v,c in P)

import json
TI=[('Gratis','Diagnóstico inicial','Respondes a ZANO con botones y un técnico revisa tus respuestas. Te llega tu perfil digital por email o en una llamada.',['Tu día a día y tu ritmo','Herramientas y tu nivel con ellas','Dispositivos y orden del escritorio','Revisado por un técnico'],'Recomendado para empezar','','Empezar ahora'),
    ('Videollamada · 45 min','Diagnóstico premium','Repasamos tu caso con alguien del equipo y te proponemos un plan. Te llega por email.',['Formulario previo con tu diagnóstico','Videollamada de 45 minutos','Plan por fases','Diagnóstico completo por email'],'Se descuenta si contratas','hl','Reservar videollamada'),
    ('Presencial','Diagnóstico VIP','Un ingeniero de IA y un técnico recorren tu empresa y ven cómo trabajáis de verdad.',['Rutina de tu equipo, en persona','Cómo os manejáis con la tecnología','Qué software mejorar o crear','Informe completo por email'],'Se descuenta si contratas','','Solicitar visita')]
tiers=''.join(f'<div class="tier {hl}"><span class="tg">{tg}</span><h3>{h}</h3><p>{p}</p><ul>{"".join(f"<li>{x}</li>" for x in li)}</ul><span class="ds">{ds}</span><a class="go" href="#zano">{go}</a></div>' for tg,h,p,li,ds,hl,go in TI)
tmini=''.join(f'<a class="tier {hl}" href="#diagnostico"><span class="tg">{tg}</span><div><h3>{h}</h3></div><span aria-hidden="true">→</span></a>' for tg,h,p,li,ds,hl,go in TI)
CA=[('aut','Autónomos','Autónomo · trabaja solo','Facturas, cobros y correos por la noche','Facturas y recordatorios de pago automáticos','−3 h',''),
    ('peq','Pequeños negocios','Tienda de barrio · 3 personas','Pasar pedidos y stock a mano','Pedidos y stock conectados con la facturación','−4 h','b'),
    ('eco','Ecommerce','Tienda online · 5 personas','Responder las mismas dudas de envíos','Respuestas automáticas y seguimiento de pedidos','−6 h','c'),
    ('sta','Startups','Startup · 8 personas','Datos repartidos en diez herramientas','Un panel con todo conectado','−7 h',''),
    ('abo','Despachos de abogados','Despacho · 6 personas','Pedir documentos a cada cliente, uno a uno','Peticiones y expedientes que se ordenan solos','−6 h','b'),
    ('ges','Gestorías','Gestoría · 7 personas','Reclamar tickets y facturas cada trimestre','Documentos que se piden y se archivan solos','−8 h','c'),
    ('con','Consultorías','Consultoría · 4 personas','Informes semanales hechos a mano en Excel','Informes que llegan hechos cada lunes','−5 h',''),
    ('nom','Nómadas digitales','Freelance · en remoto','Clientes en cinco zonas horarias y todo a mano','Agenda, facturas y avisos que van solos','−3 h','b'),
    ('edu','Centros educativos','Academia · 9 personas','Matrículas, pagos y avisos a familias a mano','Matrículas y avisos automáticos','−6 h','c'),
    ('hos','Hostelería y hoteles','Hotel · 9 personas','Confirmar reservas y responder dudas todo el día','Reservas confirmadas y respuestas automáticas','−7 h','')]
kf=[('all','Todos')]+[(k,n) for k,n,*_ in CA]
kfilt=''.join(f'<button class="{"on" if k=="all" else ""}" data-f="{k}" type="button">{l}</button>' for k,l in kf)
import re as _re
def slg(x): 
    x=x.lower();
    for a,c in zip('áéíóúñ','aeioun'): x=x.replace(a,c)
    return _re.sub(r'[^a-z0-9]+','-',x).strip('-')
HOW={'Autónomos':['Plantilla de factura conectada al banco.','Factura y recordatorio de cobro salen solos al cerrar cada trabajo.','Resumen trimestral listo para la gestoría.'],
 'Pequeños negocios':['Conectamos la caja y la tienda con el programa de gestión.','Los pedidos entran solos con su factura.','El stock se actualiza en todos los sitios a la vez.'],
 'Ecommerce':['Respuestas automáticas a las dudas de envío más repetidas.','Seguimiento del pedido enviado solo por email y mensaje.','Las incidencias llegan ordenadas al equipo.'],
 'Startups':['Conectamos CRM, facturación y soporte.','Un panel único con las cifras de cada mañana.','Avisos automáticos cuando algo se sale de lo normal.'],
 'Despachos de abogados':['Lista de documentos por tipo de caso.','Cada cliente recibe un enlace para subirlos y recordatorios automáticos.','Todo se archiva solo en la carpeta del expediente.'],
 'Gestorías':['Calendario de peticiones por cliente y trimestre.','Los clientes reciben avisos y suben sus tickets desde el móvil.','Los documentos se clasifican solos por cliente y trimestre.'],
 'Consultorías':['Conectamos las hojas de cálculo con la facturación.','Nuestros ingenieros de IA preparan un agente que redacta el resumen de la semana.','El informe llega cada lunes a las 8:00.'],
 'Nómadas digitales':['Agenda que respeta las zonas horarias de cada cliente.','Facturas y avisos de cobro automáticos.','Todo accesible desde el móvil, desde cualquier parte.'],
 'Centros educativos':['Formulario de matrícula conectado con el programa de gestión.','Pagos y recibos automáticos.','Avisos a familias por email y mensaje sin escribirlos uno a uno.'],
 'Hostelería y hoteles':['Reservas conectadas con la agenda y el PMS.','Confirmación y recordatorio automáticos.','Respuestas a las dudas más frecuentes, a cualquier hora.']}
cases=''.join(f'<a class="case" data-k="{k}" href="#caso-{slg(n)}"><div class="m vid {v}" data-cur="Ver" data-case="{slg(n)}"><span class="chip">{n}</span><span class="big">{h} / semana</span></div><b class="t">{t}</b><div class="row"><div><span class="mono">Antes</span>{a}</div><div><span class="mono">Ahora</span>{d}</div></div><span class="go2">Ver el caso →</span></a>' for k,n,t,a,d,h,v in CA)
KSD=[dict(slug=slg(n),n=n,t=t,a=a,d=d,h=h,v=v,how=HOW[n]) for k,n,t,a,d,h,v in CA]
SVD=[dict(slug='diagnostico',t='Diagnóstico',tag='Te decimos qué cambiar, y qué no.',v='b',vl='Vídeo · grabado',items=S[0][1],who=['Pequeños negocios','Despachos de abogados','Consultorías','Gestorías'],desc='Miramos cómo trabajáis hoy y te contamos, con claridad, por dónde merece la pena empezar.',how=['Hablas con ZANO o con el equipo','Vemos vuestra rutina y vuestros programas','Recibes un plan por fases con precio cerrado'],cs=['−6 h','Despacho de abogados','Detectamos que pedir documentos a cada cliente se comía un día a la semana.']),
     dict(slug='tecnologia',t='Tecnología propia',tag='Que la tecnología no domine tu negocio. Que lo domines tú.',v='',vl='Vídeo · hecho con IA',items=S[1][1],who=['Ecommerce','Hostelería y hoteles','Gestorías','Nómadas digitales'],desc='Empezamos por lo que más tiempo te quita y avanzamos contigo, sin parar el negocio.',how=['Elegimos la tarea que más duele','La automatizamos y la probamos con tu equipo','Medimos las horas recuperadas cada mes'],cs=['−7 h','Hostelería y hoteles','Las reservas se confirman y se recuerdan solas.']),
     dict(slug='web',t='Web y presencia digital',tag='Una web que trabaja por ti.',v='c',vl='Vídeo · hecho con IA',items=S[2][1],who=['Autónomos','Startups','Consultorías','Centros educativos'],desc='Clara, rápida y pensada para que te encuentren, te entiendan y te escriban.',how=['Ordenamos qué tiene que contar tu web','Diseñamos y la construimos','La conectamos con tus formularios y tu agenda'],cs=['+38 %','Consultoría','Más contactos desde la web en tres meses (dato de ejemplo).']),
     dict(slug='contenido',t='Contenido gestionado',tag='Tú grabas, nosotros hacemos el resto.',v='c',vl='Vídeo · grabado + IA',items=S[3][1],who=['Autónomos','Ecommerce','Hostelería y hoteles','Centros educativos'],desc='Convertimos lo que ya haces cada día en contenido cuidado y publicado a tiempo.',how=['Grabas con el móvil lo que ya haces','Editamos y completamos con piezas de IA','Publicamos con calendario'],cs=['3 / sem','Centros educativos','Tres publicaciones a la semana sin dedicarle una tarde.']),
     dict(slug='soporte',t='Soporte e infraestructura',tag='Equipos y sistemas que no te dan guerra.',v='b',vl='Vídeo · grabado',items=S[4][1],who=['Despachos de abogados','Gestorías','Equipos de 2 a 9 personas'],desc='Todo al día y funcionando, y alguien a quien llamar cuando algo falla.',how=['Revisamos equipos, cuentas y copias','Lo dejamos todo en orden','Te acompañamos con una cuota mensual'],cs=['0','Gestorías','Cero sustos con las copias de seguridad desde el primer mes.']),
     dict(slug='software',t='Software a medida',tag='Herramientas hechas para tu forma de trabajar.',v='',vl='Vídeo · hecho con IA',items=S[5][1],who=['Startups','Consultorías','Centros educativos'],desc='Cuando ningún programa encaja con tu negocio, lo construimos para que encaje.',how=['Entendemos tu proceso','Diseñamos la herramienta contigo','La construimos y la mantenemos'],cs=['1 panel','Consultoría','Un solo panel en lugar de cinco hojas de Excel.'])]

BODY={
"¿Qué automatizar primero en una empresa pequeña?":["Empieza por lo que se repite cada semana y nadie quiere hacer: responder lo mismo, copiar datos de un programa a otro, perseguir facturas.","#La regla de las tres preguntas","¿Se repite al menos una vez por semana? ¿Sigue siempre los mismos pasos? ¿Os quita más de una hora entre todos? Si las tres respuestas son sí, es candidata.","#Lo que no conviene automatizar","Lo que cambia cada vez, lo que necesita criterio y el trato con tus mejores clientes. Ahí es donde queremos que esté tu equipo."],
"Un lunes sin informe manual":["Vídeo grabado con el equipo de una consultoría: así era su lunes antes y así es ahora.","#Antes","Tres horas cada lunes copiando cifras de cinco hojas de cálculo.","#Ahora","El informe llega hecho a las 8:00. El lunes empieza con una reunión, no con un Excel."],
"Facturas que se envían solas al cerrar el pedido":["Cuando un pedido se marca como entregado, la factura se genera y sale al cliente sin que nadie la toque.","#Qué hace falta","Tu tienda o tu CRM, tu programa de facturación y una conexión entre los dos.","#Qué ganas","Menos errores, cobros antes y una tarea menos en la lista de cada día."],
"RGPD y AI Act explicados para una pyme":["Si usas IA con datos de clientes, hay normas que cumplir. La buena noticia: con orden desde el principio, no es complicado.","#Lo básico","Saber qué datos tratas, para qué, dónde se guardan y quién los ve.","#Cómo lo hacemos","Cada automatización de Zanovix incluye su ficha de datos y cumple RGPD y AI Act desde el primer día."],
"Así viaja un pedido de la tienda al programa":["Pieza hecha con IA que enseña, paso a paso, el recorrido de un pedido cuando todo está conectado.","#En 30 segundos","Entra el pedido, se descuenta el stock, se crea la factura y se avisa al cliente. Nadie copia nada."],
"Un hotel que dejó de confirmar reservas a mano":["Recepción pasaba la mañana llamando y escribiendo para confirmar reservas.","#Lo que cambiamos","Confirmaciones y recordatorios automáticos en un toque, y las cancelaciones liberan la habitación al momento.","#Resultado","Cinco horas a la semana de vuelta, y menos citas perdidas (datos de ejemplo)."],
"Cinco señales de que tu equipo copia y pega demasiado":["Si alguna te suena, hay horas que recuperar.","#Las señales","Los mismos datos en varios programas. Correos que siempre dicen lo mismo. Excel que alguien rehace cada semana. Facturas que se hacen a mano. Nadie sabe cuál es la versión buena de un archivo."],
"Un día con el equipo de Zanovix":["Vídeo grabado en el día a día del equipo: cómo escuchamos, ordenamos y conectamos.","#Lo que verás","Una visita a un cliente, una automatización puesta en marcha y el informe de horas a final de mes."]}
ASD=[dict(slug=slg(t),l=l,t=t,ia=bool(c),vid=('vid' in k),v=v,min=('3 min de vídeo' if 'vid' in k else '4 min de lectura'),body=BODY[t]) for k,l,t,v,c in P]
h=open('proto2_tpl.html').read()
for a,b in [('__FONT__',font),('__XMARK__',XMARK),('__LOGOC__',LOGOC),('__LOGOR__',LOGOR),('__LOGOL__',LOGOL),('__THUMBS__',''.join(th)),('__WORK1__',W1),('__WORK2__',W2),('__HUB3__',hub),('__SVCS__',svcs),('__VALS__',vals),('__POSTS__',posts),('__TIERS_MINI__',tmini),('__TIERS__',tiers),('__KFILT__',kfilt),('__CASES__',cases),('__SVDATA__',json.dumps(SVD,ensure_ascii=False)),('__KSDATA__',json.dumps(KSD,ensure_ascii=False)),('__ASDATA__',json.dumps(ASD,ensure_ascii=False)),('__PLANET__',open('planet.txt').read()),('__EARTH__',open('earth.txt').read()),('__TOPO__',open('topo.txt').read()),('__NIGHT__',open('night.txt').read()),('__ARBORA__',open('arbora.txt').read()),('__SOPORTE__',open('soporte.txt').read()),('__MEDIDA__',open('medida.txt').read()),('__REELIMG__',open('reelimg.txt').read()),('__CONSULT__',open('consult.txt').read())]:
    assert a in h, a; h=h.replace(a,b)
open('out/zanovix-prototipo.html','w').write(h); print(len(h))
