# Genera data/tienda.json: el catálogo de respaldo del widget de compra (assets/tienda.js) por si Supabase no responde.
# Debe coincidir con los productos de Pétalo en Qiu Store (Qiu OS → Qiu Store → Productos, tienda Pétalo): mismos SKU.
# Los precios reales los manda Qiu Store al publicar; Qiu OS siempre vuelve a calcularlos al pagar.
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = 'https://flores.qiuagency.com/img/'
# id, nombre, categoría, precio, resumen, foto, etiqueta, destacado
P = [
    ('promesa', 'Promesa', 'premium', 89, 'Doce rosas rojas con un estuche de terciopelo y su sortija.', 'promesa', 'Nuevo', True),
    ('pasion', 'Pasión', 'ramo', 64, 'Una docena de rosas rojas de tallo largo, nube y eucalipto.', 'pasion', 'Más pedido', False),
    ('aurora', 'Aurora', 'ramo', 58, 'Peonías rosadas, rosas de jardín y eucalipto.', 'aurora', '', False),
    ('solsticio', 'Solsticio', 'ramo', 45, 'Girasoles, margaritas y nube en papel kraft.', 'solsticio', '', False),
    ('lavanda', 'Lavanda', 'ramo', 52, 'Lisianthus lila, anémonas blancas y lavanda.', 'lavanda', '', False),
    ('marea', 'Marea', 'ramo', 56, 'Hortensias azules, rosas blancas y eucalipto.', 'marea', '', False),
    ('champan', 'Champán', 'ramo', 60, 'Peonías y rosas color melocotón.', 'champan', '', False),
]
prods = []
for pid, name, cat, price, summary, img, badge, feat in P:
    prods.append({
        'id': pid, 'nombre': name, 'categoria': cat, 'categoria_nombre': 'Colección premium' if cat == 'premium' else 'Ramos', 'resumen': summary, 'descripcion': summary,
        'precio': price, 'precio_antes': None, 'moneda': 'USD', 'fotos': [IMG + img + '.webp'], 'etiqueta': badge, 'guia_tallas': '',
        'destacado': feat, 'por_encargo': True, 'dias_encargo': 0, 'agotado': False,
        'variantes': [{'sku': 'PT-' + pid.replace('-', '').upper()[:14], 'talla': '', 'color': '', 'precio': price, 'disponible': True, 'max': 20, 'pocas': False}],
    })
data = {
    'productos': prods,
    'ajustes': {
        'tienda': 'petalo', 'nombre': 'Pétalo Atelier Floral', 'pagar': 'https://qiuos.page.gd/tienda/pagar', 'seguir': 'https://qiuos.page.gd/tienda/pedido',
        'entregas': {'delivery': 'Delivery a domicilio', 'retiro': 'Retiro en el atelier'}, 'delivery': 5, 'delivery_gratis_desde': 0, 'zona': 'Caracas',
        'retiro': 'Atelier Pétalo, Av. Principal, Caracas · lunes a sábado de 8:00 a. m. a 7:00 p. m.', 'whatsapp': '584248831167',
        'corte': '14:00', 'cerrado': '0',
        'horarios': {'manana': 'Mañana · 9:00 a. m. a 12:00 m.', 'tarde': 'Tarde · 12:00 m. a 4:00 p. m.', 'noche': 'Final de la tarde · 4:00 a 7:00 p. m.'},
        'activa': True,
    },
    'respaldo': True,
}
open(os.path.join(ROOT, 'data', 'tienda.json'), 'w').write(json.dumps(data, ensure_ascii=False, indent=1) + '\n')
print('data/tienda.json:', len(prods), 'productos')
