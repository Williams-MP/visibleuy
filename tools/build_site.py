#!/usr/bin/env python3
"""Genera las 4 páginas de VisibleUY con cabecera y pie compartidos."""
import pathlib, sys

OUT = pathlib.Path(sys.argv[1])

WA_SVG = '<svg viewBox="0 0 32 32" aria-hidden="true"><path d="M16 3C8.8 3 3 8.7 3 15.8c0 2.5.7 4.9 2 7L3 29l6.4-2c2 1.1 4.3 1.7 6.6 1.7 7.2 0 13-5.7 13-12.8S23.2 3 16 3zm0 23.4c-2.1 0-4.1-.6-5.8-1.6l-.4-.2-3.8 1.2 1.2-3.7-.3-.4a10.4 10.4 0 0 1-1.7-5.8C5.2 10 10 5.3 16 5.3S26.8 10 26.8 15.9 22 26.4 16 26.4zm5.9-7.8c-.3-.2-1.9-.9-2.2-1-.3-.1-.5-.2-.7.2l-1 1.2c-.2.2-.4.2-.7.1-.3-.2-1.4-.5-2.6-1.6-1-.9-1.6-1.9-1.8-2.2-.2-.3 0-.5.1-.7l.5-.6.3-.5v-.5l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6c-.2 0-.6.1-.9.4-.3.3-1.1 1.1-1.1 2.7s1.2 3.1 1.3 3.3c.2.2 2.3 3.5 5.5 4.9 2.7 1.1 3.3.9 3.9.8.6-.1 1.9-.8 2.2-1.5.3-.7.3-1.4.2-1.5-.1-.2-.3-.3-.6-.4z"/></svg>'

ICON = {
 "personas": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M23 21v-2a4 4 0 0 0-3-3.87M16 3.13a4 4 0 0 1 0 7.75"/></svg>',
 "telefono": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>',
 "estrella": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polygon points="12 2 15.1 8.3 22 9.3 17 14.1 18.2 21 12 17.8 5.8 21 7 14.1 2 9.3 8.9 8.3 12 2"/></svg>',
 "trofeo": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M6 9H4.5a2.5 2.5 0 0 1 0-5H6M18 9h1.5a2.5 2.5 0 0 0 0-5H18M4 22h16M10 14.7V17c0 .6-.5 1-1 1.2C7.9 18.8 7 20.2 7 22M14 14.7V17c0 .6.5 1 1 1.2 1.1.6 2 2 2 3.8M18 2H6v7a6 6 0 0 0 12 0V2z"/></svg>',
 "regalo": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="20 12 20 22 4 22 4 12"/><rect x="2" y="7" width="20" height="5"/><line x1="12" y1="22" x2="12" y2="7"/><path d="M12 7H7.5a2.5 2.5 0 0 1 0-5C11 2 12 7 12 7zM12 7h4.5a2.5 2.5 0 0 0 0-5C13 2 12 7 12 7z"/></svg>',
 "pin": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/></svg>',
 "info": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/><line x1="8" y1="13" x2="16" y2="13"/><line x1="8" y1="17" x2="14" y2="17"/></svg>',
 "etiquetas": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M20.6 13.4l-7.2 7.2a2 2 0 0 1-2.8 0L2 12V2h10l8.6 8.6a2 2 0 0 1 0 2.8z"/><line x1="7" y1="7" x2="7.01" y2="7"/></svg>',
 "texto": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 20h9"/><path d="M16.5 3.5a2.1 2.1 0 0 1 3 3L7 19l-4 1 1-4z"/></svg>',
 "camara": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M23 19a2 2 0 0 1-2 2H3a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h4l2-3h6l2 3h4a2 2 0 0 1 2 2z"/><circle cx="12" cy="13" r="4"/></svg>',
 "megafono": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 11l18-5v12L3 14v-3z"/><path d="M11.6 16.8a3 3 0 1 1-5.8-1.6"/></svg>',
 "grafico": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><line x1="18" y1="20" x2="18" y2="10"/><line x1="12" y1="20" x2="12" y2="4"/><line x1="6" y1="20" x2="6" y2="14"/></svg>',
 "llave": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 2l-2 2m-7.6 7.6a5.5 5.5 0 1 1-7.8 7.8 5.5 5.5 0 0 1 7.8-7.8zm0 0L15.5 7.5m0 0l3 3L22 7l-3-3m-3.5 3.5L19 4"/></svg>',
 "corazon": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M20.8 4.6a5.5 5.5 0 0 0-7.8 0L12 5.7l-1-1.1a5.5 5.5 0 0 0-7.8 7.8l1 1.1L12 21l7.8-7.5 1-1.1a5.5 5.5 0 0 0 0-7.8z"/></svg>',
 "ojo": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M1 12s4-8 11-8 11 8 11 8-4 8-11 8-11-8-11-8z"/><circle cx="12" cy="12" r="3"/></svg>',
 "mail": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 4h16a2 2 0 0 1 2 2v12a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2z"/><polyline points="22 6 12 13 2 6"/></svg>',
 "casa": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 9l9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><polyline points="9 22 9 12 15 12 15 22"/></svg>',
}

def ic(name, color=""):
    return f'<div class="icono {color}">{ICON[name]}</div>'

def head(title, desc, canonical):
    return f'''<!DOCTYPE html>
<html lang="es-UY">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="https://visibleuy.com.uy/{canonical}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:locale" content="es_UY">
<meta property="og:image" content="https://visibleuy.com.uy/img/logo.png">
<meta name="theme-color" content="#0B3D91">
<link rel="icon" type="image/svg+xml" href="img/icono.svg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/styles.css?v=3">
</head>
<body>
'''

NAV = [("index.html", "Inicio"), ("servicios.html", "Servicios"), ("nosotros.html", "Sobre nosotros")]

def header(active):
    links = "".join(
        f'<a href="{h}"{" class=\"activo\"" if h == active else ""}>{t}</a>' for h, t in NAV)
    contacto_cls = ' activo' if active == 'contacto.html' else ''
    return f'''<header class="cabecera">
  <div class="contenedor">
    <a href="index.html" class="logo" aria-label="VisibleUY, inicio"><img src="img/logo.svg" alt="VisibleUY" width="154" height="44"></a>
    <button class="nav-toggle" aria-label="Abrir menú" aria-expanded="false"><span></span><span></span><span></span></button>
    <nav class="nav">
      {links}
      <a href="contacto.html" class="btn btn-principal{contacto_cls}">Asesoría gratis</a>
    </nav>
  </div>
</header>
<div class="franja"></div>
<main>
'''

FOOTER = f'''</main>
<footer class="pie">
  <div class="contenedor">
    <div>
      <img src="img/logo-blanco.svg" alt="VisibleUY" width="147" height="42">
      <p>Optimizamos fichas de Google Maps para que los comercios de barrio tengan más clientes. Montevideo, Uruguay.</p>
    </div>
    <div>
      <h4>Páginas</h4>
      <a href="index.html">Inicio</a>
      <a href="servicios.html">Servicios</a>
      <a href="nosotros.html">Sobre nosotros</a>
      <a href="contacto.html">Contacto</a>
    </div>
    <div>
      <h4>Contacto</h4>
      <a href="#" data-wa>WhatsApp</a>
      <a href="#" data-email>visibleuy.uy@gmail.com</a>
      <span>Paso de la Arena y alrededores, Montevideo</span>
    </div>
    <div class="legal">© <span id="anio">2026</span> VisibleUY. Hecho en Uruguay. · <a href="privacidad.html" style="display:inline">Política de privacidad</a></div>
  </div>
</footer>
<a href="#" class="wa-flotante" data-wa aria-label="Escribinos por WhatsApp">{WA_SVG}</a>
<script src="js/config.js"></script>
<script src="js/main.js"></script>
<!-- Cloudflare Web Analytics --><script type="module" src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon='{{"token": "e0abf9e5b50d48aabd1204b0b3fe528b"}}'></script><!-- End Cloudflare Web Analytics -->
</body>
</html>
'''

def cta(titulo, texto, boton):
    return f'''<section class="seccion">
  <div class="contenedor">
    <div class="cta reveal">
      <h2>{titulo}</h2>
      <p>{texto}</p>
      <div class="botones">
        <a href="contacto.html" class="btn btn-amarillo">{boton}</a>
        <a href="#" data-wa class="btn btn-secundario">{WA_SVG} WhatsApp</a>
      </div>
    </div>
  </div>
</section>
'''

# ---------------- INICIO ----------------
inicio = head("VisibleUY | Que tus clientes te encuentren en Google Maps",
              "Optimizamos la ficha de Google de tu negocio para que aparezcas en Google Maps cuando tus vecinos buscan lo que vendés. Asesoría gratuita en Montevideo.",
              "") + header("index.html") + f'''
<section class="hero">
  <div class="contenedor">
    <div>
      <span class="etiqueta">📍 Paso de la Arena y alrededores</span>
      <h1>Que tus clientes te encuentren en <span>Google Maps</span></h1>
      <p class="sub">Optimizamos la ficha de tu negocio para que aparezcas cuando tus vecinos buscan lo que vendés.</p>
      <div class="botones">
        <a href="contacto.html" class="btn btn-principal">Pedí tu asesoría gratuita</a>
        <a href="#" data-wa class="btn btn-secundario">{WA_SVG} Escribinos por WhatsApp</a>
      </div>
    </div>
    <div class="hero-visual" aria-hidden="true">
      <div class="mapa">
        <div class="mapa-fondo">
          <img class="pin-gris" src="img/icono.svg" alt="" style="left:15%;top:18%">
          <img class="pin-gris" src="img/icono.svg" alt="" style="left:75%;top:60%">
          <img class="pin-gris" src="img/icono.svg" alt="" style="left:25%;top:65%">
          <img class="pin" src="img/icono.svg" alt="">
        </div>
        <div class="ficha">
          <h3>Tu Negocio</h3>
          <div class="estrellas">★★★★★<small>4,9 (128 reseñas)</small></div>
          <div class="meta"><b>Abierto</b> · Cierra a las 20:00 · A 400 m</div>
          <div class="ficha-botones"><span>Llamar</span><span>Cómo llegar</span><span>WhatsApp</span></div>
        </div>
      </div>
      <div class="globo globo-1"><span class="num">+</span> llamadas</div>
      <div class="globo globo-2"><span class="num">★</span> más reseñas</div>
    </div>
  </div>
</section>

<section class="seccion">
  <div class="contenedor dos-col">
    <div class="reveal">
      <span class="etiqueta">Por qué importa</span>
      <h2>Hoy tus clientes te buscan en el celular</h2>
      <p>Cuando alguien necesita una panadería, un taller o una peluquería, lo primero que hace es buscar en el celular.</p>
      <p>Los negocios que aparecen arriba en el mapa se llevan la mayoría de las llamadas y visitas. Los que no aparecen, o aparecen con datos viejos, pierden clientes sin enterarse.</p>
    </div>
    <div class="destaque reveal">
      <h3>Una ficha bien hecha tiene:</h3>
      <ul>
        <li>Horarios, teléfono y dirección al día</li>
        <li>Fotos lindas del local y los productos</li>
        <li>Muchas reseñas y bien respondidas</li>
        <li>Las categorías correctas para aparecer</li>
        <li>Novedades y ofertas publicadas</li>
      </ul>
    </div>
  </div>
</section>

<section class="seccion humo">
  <div class="contenedor">
    <div class="centro">
      <span class="etiqueta">Beneficios</span>
      <h2>Lo que gana tu negocio</h2>
      <p class="intro">Estar bien en Google Maps es la vidriera más vista del barrio, y no pagás publicidad.</p>
    </div>
    <div class="grilla">
      <div class="tarjeta reveal">{ic("personas")}<h3>Más clientes en tu puerta</h3><p>Aparecés cuando buscan "cerca de mí" en tu zona.</p></div>
      <div class="tarjeta reveal">{ic("telefono","verde")}<h3>Más llamadas y mensajes</h3><p>Tu teléfono y WhatsApp a un toque desde el mapa.</p></div>
      <div class="tarjeta reveal">{ic("estrella","amarillo")}<h3>Más confianza</h3><p>Fotos lindas, horarios al día y buenas reseñas hacen que te elijan a vos.</p></div>
      <div class="tarjeta reveal">{ic("trofeo")}<h3>Le ganás a la competencia</h3><p>Si tu competencia tiene la ficha mejor cuidada, se queda con tus clientes. Que no pase.</p></div>
      <div class="tarjeta reveal">{ic("regalo","verde")}<h3>Sin pagar publicidad</h3><p>Estar en Google es gratis: solo hay que tener la ficha bien hecha y activa.</p></div>
    </div>
  </div>
</section>

<section class="seccion">
  <div class="contenedor">
    <div class="centro">
      <span class="etiqueta">Cómo trabajamos</span>
      <h2>Tres pasos simples</h2>
      <p class="intro">Sin vueltas ni palabras raras. Te explicamos todo y te mostramos los resultados.</p>
    </div>
    <div class="pasos">
      <div class="paso reveal"><h3>Asesoría gratuita</h3><p>Revisamos tu ficha actual (o vemos si no tenés) y te contamos qué se puede mejorar.</p></div>
      <div class="paso reveal"><h3>Optimización</h3><p>Completamos y mejoramos tu ficha: datos, categorías, fotos, descripción y más.</p></div>
      <div class="paso reveal"><h3>Seguimiento</h3><p>Te ayudamos a conseguir reseñas y a mantener la ficha activa para que siga subiendo.</p></div>
    </div>
  </div>
</section>
''' + cta("¿Querés saber cómo está tu negocio en Google Maps?",
          "Te hacemos un diagnóstico gratis y sin compromiso. Por WhatsApp, por formulario o te visitamos en tu local.",
          "Quiero mi asesoría gratis") + FOOTER

# ---------------- SERVICIOS ----------------
servicios = head("Servicios | VisibleUY: optimización de fichas de Google Maps",
                 "Creamos, completamos y mantenemos la ficha de Google de tu negocio: datos, categorías, fotos, reseñas y publicaciones. Montevideo.",
                 "servicios.html") + header("servicios.html") + f'''
<section class="pag-cabecera">
  <div class="contenedor">
    <span class="etiqueta">Servicios</span>
    <h1>Tu ficha de Google, lista para vender</h1>
    <p>La ficha de Google (Perfil de Empresa) es lo que ve la gente cuando te busca en Google o en Maps. Nosotros nos encargamos de que esté completa, prolija y activa.</p>
  </div>
</section>

<section class="seccion">
  <div class="contenedor">
    <div class="centro"><h2>Qué incluye la optimización</h2></div>
    <div class="grilla">
      <div class="tarjeta reveal">{ic("llave")}<h3>Creación o recuperación</h3><p>Si no tenés ficha, la creamos. Si la perdiste o la hizo otra persona, te ayudamos a recuperarla.</p></div>
      <div class="tarjeta reveal">{ic("info","verde")}<h3>Datos completos</h3><p>Nombre, dirección, teléfono, WhatsApp, horarios, feriados y zona de cobertura.</p></div>
      <div class="tarjeta reveal">{ic("etiquetas","amarillo")}<h3>Categorías y servicios</h3><p>Elegimos las categorías justas para que Google te muestre en las búsquedas correctas.</p></div>
      <div class="tarjeta reveal">{ic("texto")}<h3>Descripción que vende</h3><p>Un texto claro con lo que hacés y lo que te diferencia.</p></div>
      <div class="tarjeta reveal">{ic("camara","verde")}<h3>Fotos profesionales</h3><p>Te visitamos y sacamos fotos del local, productos y equipo, o te ayudamos con las tuyas.</p></div>
      <div class="tarjeta reveal">{ic("estrella","amarillo")}<h3>Reseñas</h3><p>Un sistema simple con código QR para pedir reseñas a tus clientes, y ayuda para responderlas.</p></div>
      <div class="tarjeta reveal">{ic("megafono")}<h3>Publicaciones</h3><p>Novedades, ofertas y eventos en tu ficha para que se vea activa.</p></div>
      <div class="tarjeta reveal">{ic("grafico","verde")}<h3>Informe de resultados</h3><p>Te mostramos cuántas personas te vieron, llamaron o pidieron cómo llegar.</p></div>
    </div>
  </div>
</section>

<section class="seccion humo">
  <div class="contenedor">
    <div class="centro">
      <span class="etiqueta">Planes</span>
      <h2>Elegí cómo empezar</h2>
      <p class="intro">Arrancá con el diagnóstico gratis y después decidís.</p>
    </div>
    <div class="planes">
      <div class="plan reveal">
        <h3>Diagnóstico</h3>
        <div class="precio">Gratis</div>
        <div class="para">Para todos los negocios</div>
        <ul><li>Revisión de tu ficha actual</li><li>Comparación con tu competencia</li><li>Recomendaciones concretas</li></ul>
        <a href="contacto.html" class="btn btn-secundario">Pedir diagnóstico</a>
      </div>
      <div class="plan destacado reveal">
        <h3>Puesta a punto</h3>
        <div class="precio">Consultá</div>
        <div class="para">Para fichas incompletas o negocios sin ficha</div>
        <ul><li>Optimización completa, una sola vez</li><li>Datos, categorías y descripción</li><li>Fotos del local</li><li>Kit de reseñas con QR</li></ul>
        <a href="contacto.html" class="btn btn-principal">Quiero empezar</a>
      </div>
      <div class="plan reveal">
        <h3>Mantenimiento mensual</h3>
        <div class="precio">Consultá</div>
        <div class="para">Para seguir subiendo mes a mes</div>
        <ul><li>Publicaciones y ofertas</li><li>Gestión de reseñas</li><li>Fotos nuevas</li><li>Informe mensual</li></ul>
        <a href="contacto.html" class="btn btn-secundario">Consultar</a>
      </div>
    </div>
  </div>
</section>
''' + cta("Pedí tu diagnóstico gratis", "En una charla corta te decimos cómo está tu ficha y qué mejorar.", "Pedí tu diagnóstico gratis") + FOOTER

# ---------------- NOSOTROS ----------------
nosotros = head("Sobre nosotros | VisibleUY",
                "VisibleUY nace en Paso de la Arena para que los comercios de barrio de Montevideo aparezcan en Google Maps.",
                "nosotros.html") + header("nosotros.html") + f'''
<section class="pag-cabecera">
  <div class="contenedor">
    <span class="etiqueta">Sobre nosotros</span>
    <h1>Del barrio, para el barrio</h1>
  </div>
</section>

<section class="seccion">
  <div class="contenedor dos-col">
    <div class="foto-real reveal">
      <img src="img/adriana.jpg" alt="Adriana, fundadora de VisibleUY" width="640" height="800" loading="lazy">
    </div>
    <div class="reveal">
      <p style="font-size:1.15rem">Soy <strong>Adriana</strong>, vecina de Paso de la Arena. Creé VisibleUY porque vi muchos comercios de la zona con buenos productos y buena atención, pero invisibles en Google.</p>
      <p>Mi trabajo es que la gente que busca lo que vos ofrecés te encuentre, te llame y llegue a tu puerta.</p>
      <p>Trabajo de forma cercana y personal: te visito, te explico todo en palabras simples y te muestro los resultados. Nada de contratos raros ni letra chica.</p>
      <a href="contacto.html" class="btn btn-principal">Hablemos</a>
    </div>
  </div>
</section>

<section class="seccion humo">
  <div class="contenedor">
    <div class="centro"><h2>Por qué elegirnos</h2></div>
    <div class="grilla">
      <div class="tarjeta reveal">{ic("casa")}<h3>Cercanía</h3><p>Conocemos la zona y a sus comercios. Podemos visitarte en persona.</p></div>
      <div class="tarjeta reveal">{ic("corazon","verde")}<h3>Claridad</h3><p>Te explicamos qué hacemos y por qué, sin tecnicismos.</p></div>
      <div class="tarjeta reveal">{ic("grafico","amarillo")}<h3>Resultados medibles</h3><p>Cada mes ves cuántas personas te encontraron.</p></div>
      <div class="tarjeta reveal">{ic("pin")}<h3>Especialistas en Google Maps</h3><p>Nos enfocamos solo en esto, y lo hacemos bien.</p></div>
    </div>
  </div>
</section>
''' + cta("¿Charlamos sobre tu negocio?", "La primera asesoría es gratis y sin compromiso.", "Pedí tu asesoría gratis") + FOOTER

# ---------------- CONTACTO ----------------
contacto = head("Contacto | Asesoría gratuita | VisibleUY",
                "Pedí tu asesoría gratuita para mejorar tu ficha de Google Maps. Por WhatsApp, formulario o visita presencial en Paso de la Arena y alrededores.",
                "contacto.html") + header("contacto.html") + f'''
<section class="pag-cabecera">
  <div class="contenedor">
    <span class="etiqueta">Contacto</span>
    <h1>Pedí tu asesoría gratuita</h1>
    <p>Elegí cómo preferís que hablemos. Te respondemos en el día.</p>
  </div>
</section>

<section class="seccion">
  <div class="contenedor">
    <div class="opciones">
      <div class="tarjeta opcion reveal">{ic("telefono","verde")}<h3>WhatsApp</h3><p>La forma más rápida.</p><a href="#" data-wa class="btn btn-principal">Escribinos</a></div>
      <div class="tarjeta opcion reveal">{ic("mail")}<h3>Formulario</h3><p>Completá tus datos y te contactamos nosotros.</p><a href="#formulario" class="btn btn-secundario">Ir al formulario</a></div>
      <div class="tarjeta opcion reveal">{ic("casa","amarillo")}<h3>Visita presencial</h3><p>Vamos a tu local sin costo, en Paso de la Arena y barrios cercanos.</p><a href="#formulario" class="btn btn-secundario">Agendar visita</a></div>
    </div>

    <form id="form-contacto" class="formulario reveal" method="POST" action="https://formsubmit.co/642537b3163ddf753f114cb964a32da3">
      <h2 id="formulario">Contanos de tu negocio</h2>
      <input type="hidden" name="_subject" value="Nueva solicitud de asesoría - VisibleUY">
      <input type="hidden" name="_template" value="table">
      <input type="hidden" name="_next" value="https://visibleuy.com.uy/gracias.html">
      <input type="text" name="_honey" style="display:none" tabindex="-1" autocomplete="off">
      <div class="campos">
        <div class="campo"><label for="nombre">Nombre</label><input id="nombre" name="Nombre" required autocomplete="name"></div>
        <div class="campo"><label for="negocio">Nombre del negocio</label><input id="negocio" name="Negocio" required></div>
        <div class="campo"><label for="rubro">Rubro</label><input id="rubro" name="Rubro" placeholder="Ej.: peluquería, almacén, taller"></div>
        <div class="campo"><label for="barrio">Barrio</label><input id="barrio" name="Barrio"></div>
        <div class="campo"><label for="tel">Teléfono o WhatsApp</label><input id="tel" name="Telefono" type="tel" required autocomplete="tel"></div>
        <div class="campo"><label for="email">Email (opcional)</label><input id="email" name="email" type="email" autocomplete="email" placeholder="tu@email.com"></div>
        <div class="campo"><label for="ficha">¿Ya tenés ficha en Google Maps?</label>
          <select id="ficha" name="Tiene ficha"><option>No sé</option><option>Sí</option><option>No</option></select></div>
        <div class="campo"><label for="modo">¿Cómo preferís la asesoría?</label>
          <select id="modo" name="Preferencia"><option>WhatsApp</option><option>Llamada</option><option>Email</option><option>Visita presencial</option></select></div>
        <div class="campo ancho"><label for="msg">Mensaje (opcional)</label><textarea id="msg" name="Mensaje" rows="4"></textarea></div>
      </div>
      <label class="consentimiento"><input type="checkbox" name="Acepta privacidad" value="Sí" required> <span>Acepto que VisibleUY use mis datos para responder esta consulta, según la <a href="privacidad.html">Política de privacidad</a>.</span></label>
      <button type="submit" class="btn btn-principal">Enviar y pedir asesoría</button>
    </form>
  </div>
</section>

<section class="seccion humo">
  <div class="contenedor">
    <div class="centro"><h2>Preguntas frecuentes</h2></div>
    <div class="faq">
      <details><summary>¿La asesoría es realmente gratis?</summary><p>Sí. Revisamos tu ficha y te damos recomendaciones sin compromiso.</p></details>
      <details><summary>¿Necesito tener página web?</summary><p>No. La ficha de Google funciona sola, y muchos negocios consiguen clientes solo con ella.</p></details>
      <details><summary>¿Cuánto tarda en verse el resultado?</summary><p>Los cambios se ven en pocos días, y la mejora en el posicionamiento suele notarse en las semanas siguientes.</p></details>
      <details><summary>¿Pagan por aparecer primero?</summary><p>No. Trabajamos el posicionamiento natural, sin publicidad paga.</p></details>
      <details><summary>¿Qué zonas cubren?</summary><p>Por ahora Paso de la Arena y barrios cercanos para visitas. Por WhatsApp atendemos todo Uruguay.</p></details>
    </div>
  </div>
</section>
''' + FOOTER

gracias = head("¡Gracias! | VisibleUY", "Recibimos tu solicitud.", "gracias.html").replace(
    '<meta name="description"', '<meta name="robots" content="noindex">\n<meta name="description"') + header("") + f'''
<section class="pag-cabecera" style="padding:120px 0">
  <div class="contenedor">
    <h1>¡Gracias!</h1>
    <p>Recibimos tus datos y te contactamos en menos de 24 horas.</p>
    <p style="margin-top:28px"><a href="index.html" class="btn btn-principal">Volver al inicio</a></p>
  </div>
</section>
''' + FOOTER

privacidad = head("Política de privacidad | VisibleUY",
                  "Cómo VisibleUY trata los datos personales que recibe por su web, según la Ley 18.331 de Uruguay.",
                  "privacidad.html") + header("") + f'''
<section class="pag-cabecera">
  <div class="contenedor">
    <h1>Política de privacidad</h1>
    <p>Última actualización: 15 de diciembre de 2026</p>
  </div>
</section>
<section class="seccion">
  <div class="contenedor texto-legal">
    <p>En VisibleUY cuidamos tus datos personales y los tratamos según la Ley N° 18.331 de Protección de Datos Personales de Uruguay y su reglamentación.</p>

    <h2>Quién es responsable de tus datos</h2>
    <p>El responsable es Adriana, titular de VisibleUY, con domicilio en Montevideo, Uruguay. Podés escribirnos a <a href="#" data-email>visibleuy.uy@gmail.com</a> o por <a href="#" data-wa>WhatsApp</a>.</p>

    <h2>Qué datos recogemos</h2>
    <p>Solo los que nos das voluntariamente en el formulario de contacto o por WhatsApp: nombre, nombre y rubro de tu negocio, barrio, teléfono, email (si lo das), si tenés ficha en Google Maps, cómo preferís la asesoría y tu mensaje.</p>
    <p>Esta web no usa cookies de seguimiento ni herramientas de publicidad. Para saber cuántas personas la visitan usamos Cloudflare Web Analytics, que cuenta visitas de forma agregada y anónima, sin cookies y sin identificar a cada visitante.</p>

    <h2>Para qué los usamos</h2>
    <ul>
      <li>Responder tu consulta y coordinar la asesoría gratuita.</li>
      <li>Prepararte una propuesta si la pedís.</li>
      <li>Si sos cliente, prestarte el servicio contratado.</li>
    </ul>
    <p>No vendemos ni cedemos tus datos a terceros, y no te mandamos publicidad sin tu permiso.</p>

    <h2>Base legal y datos obligatorios</h2>
    <p>Tratamos tus datos con tu consentimiento, que nos das al marcar la casilla del formulario o al escribirnos. Nombre, negocio y teléfono son necesarios para poder contactarte; el resto es opcional. Si no los das, no podremos responder tu consulta.</p>

    <h2>Quién más puede verlos</h2>
    <p>Para funcionar usamos servicios de terceros que procesan los datos por cuenta nuestra: FormSubmit (envía el formulario por email), Cloudflare (estadísticas anónimas de visitas), Google (correo Gmail) y WhatsApp. Algunos de estos servicios guardan la información en servidores fuera de Uruguay. Fuera de eso, solo los compartiríamos si una ley o una autoridad competente lo exige.</p>

    <h2>Cuánto tiempo los guardamos</h2>
    <p>Mientras dure la consulta o la relación comercial, y luego hasta 2 años, salvo que nos pidas borrarlos antes o la ley exija guardarlos más tiempo.</p>

    <h2>Tus derechos</h2>
    <p>Podés pedir en cualquier momento, sin costo:</p>
    <ul>
      <li><strong>Acceso:</strong> saber qué datos tuyos tenemos.</li>
      <li><strong>Rectificación y actualización:</strong> corregir datos incorrectos o desactualizados.</li>
      <li><strong>Supresión:</strong> que borremos tus datos.</li>
      <li><strong>Oposición:</strong> que dejemos de usarlos para algún fin.</li>
    </ul>
    <p>Escribinos a <a href="#" data-email>visibleuy.uy@gmail.com</a> indicando tu nombre y lo que pedís. Te respondemos dentro de los plazos que fija la ley. Si no quedás conforme, podés recurrir a la <a href="https://www.gub.uy/unidad-reguladora-control-datos-personales/" target="_blank" rel="noopener">Unidad Reguladora y de Control de Datos Personales (URCDP)</a>.</p>

    <h2>Seguridad</h2>
    <p>La web funciona con conexión segura (HTTPS) y el acceso a los datos está limitado a quien atiende tu consulta.</p>

    <h2>Cambios</h2>
    <p>Si cambiamos esta política, publicaremos la nueva versión en esta página con su fecha.</p>
  </div>
</section>
''' + FOOTER

for name, html in {"index.html": inicio, "servicios.html": servicios, "nosotros.html": nosotros,
                   "contacto.html": contacto, "gracias.html": gracias, "privacidad.html": privacidad}.items():
    (OUT / name).write_text(html, encoding="utf-8")
print("ok")
