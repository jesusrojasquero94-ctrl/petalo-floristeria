"""Plantillas de correo de Pétalo en el formato de bloques de Qiu OS (email_templates.blocks).

python3 tools/emails.py  ->  emails/templates.json
Las vistas previas emails/*.html se generan con el mismo motor de Qiu OS (ver emails/README.md).
"""
import json, pathlib
from urllib.parse import quote

BASE = 'https://flores.qiuagency.com'
IMG = BASE + '/emails/img/'


def utm(path, content):
    sep = '&' if '?' in path else '?'
    return f'{BASE}{path}{sep}utm_source=email&utm_medium=qiu-os&utm_campaign=petalo-floristerias&utm_content={content}'


DESIGN = {
    'bg': '#F7F1EC', 'card': '#FFFFFF', 'brand': '#8E1F3D', 'accent': '#8E1F3D',
    'text': '#3A2A2E', 'btn_text': '#FFFFFF', 'font': 'georgia', 'header': 'logo',
}
MUTED = '#7A6A6E'


def h(text, level=1, align='left'):
    return {'type': 'heading', 'text': text, 'level': level, 'align': align}


def t(html, size=16, color='', align='left'):
    return {'type': 'text', 'html': html, 'size': size, 'color': color, 'align': align}


def btn(label, url, full=False, color='', text_color=''):
    return {'type': 'button', 'label': label, 'url': url, 'radius': 999, 'align': 'left', 'full': full,
            'color': color, 'text_color': text_color}


def img(src, alt, url=''):
    return {'type': 'image', 'src': IMG + src, 'alt': alt, 'url': url, 'width': 100, 'align': 'center'}


def sp(px=12):
    return {'type': 'spacer', 'height': px}


def hr():
    return {'type': 'divider', 'color': '#EADFDA', 'size': 1, 'style': 'solid'}


FIRMA = t('<p>Un saludo,<br><strong>Equipo de Qiu Agency</strong><br>'
          '<span style="color:%s">Diseño web y fotografía con IA para floristerías</span></p>' % MUTED, 15)

templates = []

# 1 · Presentación de la demo -------------------------------------------------
c = 'presentacion'
templates.append({
    'name': 'Pétalo 1 · Presentación de la demo',
    'subject': 'Una web de flores que se siente como un comercial',
    'preheader': 'Ábrela en tu teléfono: cada ramo con su pantalla, su precio y pedido directo por WhatsApp.',
    'blocks': [
        img('g-mesa.jpg', 'Ramo de rosas y peonías junto a un teléfono con la web de la floristería', utm('/', c)),
        sp(6),
        h('Tus ramos merecen más que un post de Instagram'),
        t('<p>Hola, te escribe el equipo de Qiu Agency.</p>'
          '<p>Hicimos <strong>Pétalo</strong>, una demo de sitio web para floristerías de Venezuela. '
          'Cada ramo tiene su propia pantalla, con su color, su historia y su precio, y el pedido te llega por '
          'WhatsApp ya escrito. Nada de responder «¿precio?» veinte veces al día.</p>'
          '<p>Tómate 30 segundos y ábrela en tu teléfono:</p>'),
        btn('Ver la demo en vivo', utm('/', c)),
        sp(4),
        img('hero.jpg', 'Demo Pétalo en computadora y teléfono', utm('/', c)),
        sp(8),
        {'type': 'columns',
         'left_img': IMG + 'col.jpg',
         'left_html': '<p><strong>Catálogo por ocasión</strong><br><span style="color:%s">Amor, cumpleaños, '
                      'aniversario o condolencias: el cliente filtra y elige en segundos.</span></p>' % MUTED,
         'right_img': IMG + 'arma.jpg',
         'right_html': '<p><strong>Arma tu ramo</strong><br><span style="color:%s">Toca una flor y vuela al ramo. '
                       'Ve el total al instante y lo pide así.</span></p>' % MUTED},
        sp(4),
        img('wa.jpg', 'El pedido llega a WhatsApp con ramo, fecha y tarjeta', utm('/pedidos/', c)),
        t('<p><strong>El pedido llega listo.</strong> Ramo, fecha de entrega y mensaje de la tarjeta, escritos en '
          'tu WhatsApp. Tú solo confirmas.</p>'
          '<p>Lo hacemos con <strong>tus propios ramos</strong>: tomamos las fotos de tu Instagram y las convertimos '
          'en fotos de estudio con IA. Tu sitio queda publicado en 10 a 14 días, con tu dominio.</p>'),
        btn('Quiero ver cómo quedaría la mía', utm('/propuesta/', c)),
        hr(),
        FIRMA,
    ],
})

# 2 · Seguimiento San Valentín -------------------------------------------------
c = 'san-valentin'
templates.append({
    'name': 'Pétalo 2 · Seguimiento San Valentín',
    'subject': 'San Valentín cae domingo: ¿tu catálogo está listo?',
    'preheader': 'Si firmamos antes del 22 de enero, tu web está publicada antes del 14 de febrero.',
    'blocks': [
        img('g-valentin.jpg', '14 de febrero: San Valentín 2027', utm('/', c)),
        sp(6),
        h('Que San Valentín te encuentre con la web lista'),
        t('<p>Hola de nuevo. Hace unos días te mostramos <strong>Pétalo</strong>, la demo de web cinematográfica '
          'para floristerías.</p>'
          '<p>El 14 de febrero es el día del año en que más ramos se venden, y este año cae domingo: los pedidos '
          'empiezan a llegar desde el miércoles. Con un catálogo claro y pedidos que llegan escritos, atiendes más '
          'clientes con el mismo equipo.</p>'),
        h('Las fechas', 3),
        t('<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="border-collapse:collapse">'
          '<tr><td style="padding:10px 0;border-top:1px solid #EADFDA;width:42%;color:#8E1F3D"><strong>22 de enero</strong></td>'
          '<td style="padding:10px 0;border-top:1px solid #EADFDA">Último día para firmar y llegar a tiempo</td></tr>'
          '<tr><td style="padding:10px 0;border-top:1px solid #EADFDA;color:#8E1F3D"><strong>14 días hábiles</strong></td>'
          '<td style="padding:10px 0;border-top:1px solid #EADFDA">Fotos con IA, catálogo, dominio y pruebas de pedido</td></tr>'
          '<tr><td style="padding:10px 0;border-top:1px solid #EADFDA;border-bottom:1px solid #EADFDA;color:#8E1F3D"><strong>Antes del 14 feb</strong></td>'
          '<td style="padding:10px 0;border-top:1px solid #EADFDA;border-bottom:1px solid #EADFDA">Tu web publicada y enlazada en tu Instagram</td></tr>'
          '</table>', 15),
        btn('Ver la demo otra vez', utm('/coleccion/', c)),
        t('<p>¿Prefieres que lo hablemos? Escríbenos por WhatsApp y en 15 minutos te mostramos cómo se vería '
          'con tus ramos.</p>', 15),
        btn('Escribir por WhatsApp', 'https://wa.me/584248831167?text=' + quote('Hola, vi la demo de Pétalo y quiero saber cómo quedaría con mi floristería'),
            color='#F3E7E5', text_color='#8E1F3D'),
        hr(),
        FIRMA,
    ],
})

# 3 · Paquetes y precios --------------------------------------------------------
c = 'paquetes'
ROW = ('<tr><td style="padding:16px 0;border-top:1px solid #EADFDA;vertical-align:top">'
       '<strong style="font-size:17px">{n}</strong>{tag}<br><span style="color:%s;font-size:14px">{d}</span></td>'
       '<td style="padding:16px 0 16px 12px;border-top:1px solid #EADFDA;text-align:right;vertical-align:top;white-space:nowrap">'
       '<strong style="font-size:20px;color:#8E1F3D">{p}</strong><br><span style="color:%s;font-size:13px">{m}</span></td></tr>') % (MUTED, MUTED)
TAG = ' <span style="display:inline-block;background:#F3E7E5;color:#8E1F3D;font-size:11px;letter-spacing:1px;padding:3px 8px;border-radius:999px;vertical-align:middle">RECOMENDADO</span>'
packs = [
    ('Esencial', '', 'Página con portada animada · 6 ramos con precio · pedido por WhatsApp · 6 fotos con IA', '$450', '+ $25 al mes'),
    ('Cinematográfico', TAG, 'Todo lo de la demo: ramo que florece, colección por ocasión y armador de ramos · 12 fotos con IA · 2 cambios al mes', '$950', '+ $45 al mes'),
    ('Premium', '', 'Cinematográfico + zonas y costo de delivery · ramos de temporada cada mes · 25 fotos con IA', '$1.800', '+ $90 al mes'),
]
templates.append({
    'name': 'Pétalo 3 · Paquetes y precios',
    'subject': 'Tres formas de tener tu web de flores (desde $450)',
    'preheader': 'Esencial, Cinematográfico o Premium. Tu dominio, tus fotos y tus textos son tuyos.',
    'blocks': [
        img('g-paquetes.jpg', 'Tres ramos: Esencial, Cinematográfico y Premium', utm('/propuesta/', c)),
        sp(4),
        h('Elige el tamaño que necesita tu floristería'),
        t('<p>Te dejamos los tres paquetes de <strong>Pétalo</strong>, con precios en dólares. El Cinematográfico es '
          'exactamente lo que viste en la demo.</p>'),
        t('<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="border-collapse:collapse">'
          + ''.join(ROW.format(n=n, tag=tg, d=d, p=p, m=m) for n, tg, d, p, m in packs)
          + '<tr><td colspan="2" style="border-top:1px solid #EADFDA;height:1px;line-height:1px;font-size:0">&nbsp;</td></tr></table>', 15),
        t('<p><strong>Cómo trabajamos.</strong> 50% al aprobar y 50% al publicar, en efectivo, Zelle o Binance. '
          'La mensualidad cubre hosting, SSL, copias de seguridad y los cambios del paquete, y se cancela con '
          '30 días de aviso. Al terminar de pagar, tu dominio, tus textos y tus fotos son tuyos.</p>', 15, MUTED),
        btn('Ver la propuesta completa', utm('/propuesta/', c)),
        btn('Ver la demo', utm('/', c), color='#F3E7E5', text_color='#8E1F3D'),
        hr(),
        FIRMA,
    ],
})

out = pathlib.Path(__file__).resolve().parent.parent / 'emails' / 'templates.json'
out.parent.mkdir(exist_ok=True)
out.write_text(json.dumps({'design': DESIGN, 'templates': templates}, ensure_ascii=False, indent=1))
print('ok', len(templates), out)
