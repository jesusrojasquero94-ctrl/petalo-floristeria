# Metaetiquetas compartidas: favicon, imagen para compartir, descripción y canónica.
BASE='https://flores.qiuagency.com'
def head(path,title,desc,rel):
    url=BASE+path
    return f'''<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="noindex">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#f3e7e5">
<link rel="icon" href="{rel}favicon.ico" sizes="32x32">
<link rel="icon" href="{rel}assets/icon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{rel}assets/apple-touch-icon.png">
<link rel="manifest" href="{rel}site.webmanifest">
<meta property="og:type" content="website">
<meta property="og:locale" content="es_VE">
<meta property="og:site_name" content="Pétalo Atelier Floral">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}/assets/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Ramos de rosas, peonías y girasoles de Pétalo con el titular Amor en plena flor">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{BASE}/assets/og.jpg">'''
