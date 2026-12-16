# Pétalo — Atelier Floral (demo)

Sitio web cinematográfico para floristerías, hecho por **QIU Agency** como demo de venta.
Marca ficticia: se adapta al nombre, flores y precios de cada floristería.

En vivo: https://flores.qiuagency.com
Propuesta comercial: https://flores.qiuagency.com/propuesta/

## Páginas
- `/` Inicio: intro con pétalos, seis escenas a pantalla completa (una por ramo) con tormenta de pétalos entre escenas y el armado final de los seis ramos.
- `/coleccion/` Colección con filtros por ocasión.
- `/arma-tu-ramo/` Armador interactivo: las flores vuelan al ramo y se ata con cinta.
- `/nosotros/` Historia y proceso con cinta de satén.
- `/pedidos/` Formulario que recibe el ramo elegido.
- `/propuesta/` Propuesta comercial de QIU Agency.

Las páginas interiores se generan con `python3 tools/pages.py`; los estilos y scripts compartidos están en `assets/`.

## Qué incluye (portada anterior)
- Intro con pétalos en espiral que forman una peonía.
- Portada con ramo flotante, flores sueltas con parallax, cinta de satén animada y pétalos.
- Zoom con el scroll hacia una peonía en macro.
- Colección de 6 ramos con scroll horizontal y fondos que cambian por ramo.
- Armador de ramos interactivo (flores, color de cinta, total).
- Proceso con cinta que se dibuja y formulario de pedido (demo, sin envío).

## Tienda (conectada a Qiu Store)
- `assets/tienda.js`: el widget de compra en todas las páginas. Botón «Tu pedido» en la barra, panel lateral con los
  ramos, la fecha de entrega (hoy si se pide antes de las 2:00 p. m.), el mensaje de la tarjeta, «Pagar» y «Pedir por
  WhatsApp». En el HTML basta `data-add="pasion"` en un botón y `data-price="pasion"` donde va el precio.
- Catálogo: lo publica Qiu OS → Qiu Store (tienda Pétalo) en Supabase (`tienda_catalogo_de('petalo')`, archivo
  `supabase/tiendas.sql` del repo qiu-agency). Si no responde, se usa `data/tienda.json` (se genera con
  `python3 tools/tienda.py` y lleva los mismos SKU).
- «Pagar» abre `qiuos.page.gd/tienda/pagar?t=petalo&c=PT-PASION*1`: Qiu OS vuelve a calcular precios, pide horario,
  quién recibe y datos de entrega, crea el pedido `PT-0001` y cobra (tarjeta, PayPal, Zelle, Pago Móvil, Binance).
  El cliente sigue su pedido con el enlace del correo; el equipo lo despacha en Qiu Store → Pedidos (tienda Pétalo).

## Técnica
- Un solo `index.html` estático + carpeta `img/` (WebP). GSAP 3.12.5 + ScrollTrigger desde cdnjs.
- Fotos de ramos generadas con Higgsfield (Seedream 5.5) y recortadas a transparente.
- Respeta `prefers-reduced-motion`.
- Publicado con GitHub Pages en el subdominio `flores.qiuagency.com` (CNAME en GoDaddy).

## Para adaptarlo a un cliente
1. Cambiar nombre, textos, precios y datos de contacto en `index.html`.
2. Reemplazar las fotos de `img/` por las del cliente (o generarlas en Higgsfield).
3. Conectar el formulario a WhatsApp o correo.
