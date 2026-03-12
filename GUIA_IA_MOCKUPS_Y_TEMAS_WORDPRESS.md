# Guía: IAs para mockups gratis, prompts optimizados y temas WordPress

Esta guía sirve para generar **mockups** del sitio de café B2C (Argentina y Colombia) con **IA gratuita o freemium**, y para elegir **temas WordPress gratuitos** que se adapten a esos diseños (paleta: negro, dorado, verde).

---

## 1. Paleta y requisitos de diseño (referencia)

| Uso        | Color  | Código HEX  |
|-----------|--------|-------------|
| Primario  | Negro  | `#0B0B0B`   |
| Secundario| Dorado | `#D4AF37`   |
| Terciario | Verde  | `#1F8A4D`   |

- **Tipografía**: Sans-serif (Poppins, Montserrat, Inter).
- **Estilo**: Elegante, espaciado, fotos de café, orientado a ecommerce y blog.

---

## 2. IAs que pueden generar mockups (gratis o con plan free)

### 2.1 Uizard

- **Qué es**: Herramienta de diseño de UI con IA. Genera pantallas a partir de texto o de bocetos/screenshots.
- **Plan gratis**: 2 proyectos, límite de pantallas (revisar en uizard.io).
- **URL**: https://uizard.io  
- **Ideal para**: Wireframes y mockups de páginas web y ecommerce, editable después.

### 2.2 Framer (Start with AI / Wireframer)

- **Qué es**: Constructor de sitios web; la opción "Start with AI" genera layouts desde un prompt.
- **Plan gratis**: Sitios con subdominio .framer.ai, limitaciones en páginas/uso.
- **URL**: https://framer.com → "Start with AI".
- **Ideal para**: Ver una web completa generada por IA (luego puedes tomar capturas como referencia para WordPress).

### 2.3 Figma + plugins con IA

- **Qué es**: Editor de diseños; plugins como **Magician**, **Diagram**, **Galileo AI** generan UI desde descripciones.
- **Plan gratis**: 3 archivos, uso personal.
- **URL**: https://figma.com → Recursos → Plugins.
- **Ideal para**: Diseños más controlados y reutilizables; exportar imágenes para guiar maquetación en WordPress.

### 2.4 Otras opciones (investigar disponibilidad free)

- **Visily** (visily.ai): IA para wireframes y prototipos; suele tener trial/free tier.
- **Galileo AI** (usado vía Figma o web): genera UI a partir de texto.
- **Mockey.ai**: Más orientado a mockups de producto (empaques, etc.); útil para imágenes de productos de café.

---

## 3. Prompts optimizados por tipo de página

Copia y pega el prompt que corresponda; en las herramientas en inglés puedes usar la versión en inglés para mejor resultado.

### 3.1 Home (página de inicio)

**Español (Uizard / Framer / Figma):**

```
Diseño de página de inicio para ecommerce de café de especialidad B2C, Argentina y Colombia.

Colores: negro #0B0B0B (header, footer, títulos), dorado #D4AF37 (botones, precios, detalles), verde #1F8A4D (badges, CTAs secundarios). Fondo blanco y gris muy claro en secciones. Tipografía sans-serif moderna (Poppins o Montserrat).

Estructura:
1. Header fijo: logo, menú (Inicio, Tienda, Blog, Sobre nosotros, Contacto), botón "Ver tienda" dorado.
2. Hero: imagen grande de café a la derecha; izquierda título "Café de especialidad a tu casa en Argentina y Colombia", subtítulo corto, botón dorado "Ver tienda", botón outline "Nuestra historia". Sellos: "Envíos AR y CO", "Pagos seguros".
3. Sección beneficios: 4 columnas con iconos (origen trazable, tostado reciente, envíos rápidos, pagos seguros). Título en negro, iconos en verde o dorado.
4. Productos destacados: título "Nuestros cafés más elegidos", grid 3-4 tarjetas: imagen, nombre, precio en dorado, botón verde "Agregar al carrito".
5. Testimonios: fondo negro, texto blanco, títulos en dorado.
6. CTA final: fondo verde, texto blanco, botón dorado "Ir a la tienda".
7. Footer negro: logo, enlaces, redes. Diseño limpio y profesional para WordPress/WooCommerce.
```

**English (for better AI results in some tools):**

```
Homepage design for specialty coffee ecommerce B2C, Argentina and Colombia.

Colors: black #0B0B0B (header, footer, headings), gold #D4AF37 (buttons, prices, accents), green #1F8A4D (badges, secondary CTAs). White and light gray backgrounds. Modern sans-serif (Poppins or Montserrat).

Structure:
1. Fixed header: logo, nav (Home, Shop, Blog, About, Contact), gold "Shop now" button.
2. Hero: large coffee image right; left side: headline "Specialty coffee to your door in Argentina and Colombia", short subtitle, gold primary button "Shop now", outline "Our story". Trust badges: "Shipping AR & CO", "Secure payment".
3. Benefits: 4 columns with icons (traceable origin, fresh roasting, fast shipping, secure payment). Black headings, green/gold icons.
4. Featured products: heading "Our bestsellers", 3-4 card grid: image, name, gold price, green "Add to cart".
5. Testimonials: black background, white text, gold accents.
6. Final CTA: green background, white text, gold button "Go to shop".
7. Black footer: logo, links, social. Clean, professional, suitable for WordPress/WooCommerce.
```

---

### 3.2 Tienda (listado de productos)

**Español:**

```
Página de tienda (shop listing) para ecommerce de café. Paleta: negro, dorado #D4AF37, verde #1F8A4D.

Header igual que home. Sidebar izquierda: filtros (Tipo: grano/molido, Intensidad: suave/medio/intenso, Origen: Colombia/Brasil/Centroamérica). Área principal: grid de productos 3-4 columnas. Cada tarjeta: imagen, nombre en negro, notas de sabor en gris, precio en dorado, botón verde "Ver" o "Agregar al carrito". Barra superior con ordenar por: Más vendidos, Precio. Fondo gris claro, tarjetas blancas. Estilo WooCommerce.
```

**English:**

```
Shop page for coffee ecommerce. Colors: black, gold #D4AF37, green #1F8A4D.

Same header as home. Left sidebar: filters (Type: whole bean/ground, Intensity: mild/medium/strong, Origin: Colombia/Brazil/Central America). Main area: 3-4 column product grid. Each card: image, black product name, gray flavor notes, gold price, green "View" or "Add to cart". Top bar: sort by Bestsellers, Price. Light gray background, white cards. WooCommerce style.
```

---

### 3.3 Página de producto

**Español:**

```
Página de producto única para tienda de café. Dos columnas: izquierda galería de imágenes (paquete, granos, taza). Derecha: nombre producto negro, badge "Nuevo" verde, precio grande dorado, selectores variaciones (250g/500g/1kg, grano/molido), cantidad, botón principal dorado "Añadir al carrito", botón secundario borde verde "Favoritos". Debajo: pestañas Descripción, Notas de sabor, Envíos Argentina/Colombia, Reseñas. Al final bloque "Productos relacionados". Colores: negro #0B0B0B, dorado #D4AF37, verde #1F8A4D.
```

**English:**

```
Single product page for coffee shop. Two columns: left image gallery (package, beans, cup). Right: black product name, green "New" badge, large gold price, variation selectors (250g/500g/1kg, whole/ground), quantity, gold "Add to cart", green outline "Favorites". Below: tabs Description, Flavor notes, Shipping AR/CO, Reviews. Bottom: "Related products" block. Colors: black #0B0B0B, gold #D4AF37, green #1F8A4D.
```

---

### 3.4 Blog (listado)

**Español:**

```
Listado de blog para marca de café. Header negro con logo y menú. Título "Blog" en negro. Grid de entradas: imagen destacada, etiqueta categoría verde, título negro, extracto gris, enlace "Leer más" dorado. Fondo blanco, tarjetas con sombra sutil. Footer negro. Paleta negro, dorado, verde.
```

**English:**

```
Blog listing for coffee brand. Black header with logo and nav. "Blog" title black. Post grid: featured image, green category tag, black title, gray excerpt, gold "Read more". White background, subtle card shadow. Black footer. Colors black, gold, green.
```

---

### 3.5 Sobre nosotros

**Español:**

```
Página "Sobre nosotros" para marca de café B2C. Secciones alternadas: 1) Fondo blanco: historia con imagen y texto negro. 2) Fondo negro: misión y visión, texto blanco, iconos/accentos dorado y verde. 3) Fondo blanco: equipo o proceso con fotos en tarjetas con borde dorado. CTA final fondo verde, botón dorado "Ver tienda". Header y footer negro.
```

**English:**

```
About us page for coffee B2C brand. Alternating sections: 1) White: story with image and black text. 2) Black: mission and vision, white text, gold and green accents. 3) White: team or process in cards with gold border. Final CTA green bg, gold "Shop" button. Black header and footer.
```

---

### 3.6 Contacto

**Español:**

```
Página de contacto tienda de café. Mitad izquierda: formulario sobre fondo blanco (nombre, email, mensaje), botón enviar dorado. Mitad derecha: bloque fondo negro con email, teléfono/WhatsApp, horarios en blanco; iconos dorado o verde. Header negro, footer negro. Paleta negro #0B0B0B, dorado #D4AF37, verde #1F8A4D.
```

**English:**

```
Contact page for coffee shop. Left: form on white (name, email, message), gold submit button. Right: black block with email, phone/WhatsApp, hours in white; gold or green icons. Black header and footer. Colors black #0B0B0B, gold #D4AF37, green #1F8A4D.
```

---

## 4. Tutorial paso a paso por herramienta

### 4.1 Uizard

1. Entra en **https://uizard.io** y crea cuenta (plan free).
2. Clic en **Create new design** → elige **Website** o **Web app**.
3. Usa **Autodesigner** o **Text to design**: pega uno de los prompts de la sección 3 (por ejemplo Home).
4. Espera la generación; edita pantallas si hace falta (textos, colores con la paleta indicada).
5. Exporta o descarga capturas de pantalla para usar como referencia en WordPress.
6. Repite para Tienda, Producto, Blog, Sobre nosotros, Contacto con sus prompts.

**Consejo**: Si pide "screens", indica "1 screen" para home y "1 screen" para tienda, etc., para no gastar muchas pantallas en el free tier.

---

### 4.2 Framer (Start with AI)

1. Entra en **https://framer.com** e inicia sesión.
2. En el dashboard, clic en **Start with AI** (o "Create new" → "From AI").
3. Pega el prompt de **Home** en inglés (sección 3.1).
4. Framer generará una o varias páginas; revisa y pide "Regenerate" o ajusta con nuevos prompts (ej.: "Make header black and add gold CTA button").
5. Toma capturas de pantalla (full page si puedes) para cada vista: Home, lista de productos, producto, blog, sobre nosotros, contacto.
6. Usa esas imágenes como **referencia visual** al maquetar en WordPress (no hace falta exportar código; el diseño es para guiarte).

---

### 4.3 Figma + plugin con IA

1. Abre **https://figma.com** y crea un archivo nuevo (o usa el plan free).
2. Menú **Plugins** → **Find more plugins** → busca **"Magician"**, **"Galileo AI"** o **"Diagram"**.
3. Instala uno (suelen tener opción de generar UI desde texto).
4. Ejecuta el plugin y pega el prompt en **inglés** (p. ej. Home de la sección 3.1).
5. El plugin generará frames o componentes; colócalos en la página y ajusta colores a #0B0B0B, #D4AF37, #1F8A4D.
6. Duplica frames y cambia el contenido para Tienda, Producto, Blog, etc., reutilizando el mismo estilo.
7. Exporta como PNG/JPG (Frame → Export) para cada pantalla y guárdalas en una carpeta "Mockups" para WordPress.

---

## 5. Temas WordPress gratuitos que se adaptan a estos mockups

Los mockups propuestos (negro, dorado, verde, WooCommerce, blog) se pueden replicar en WordPress con temas que permitan **cambiar colores globalmente** y sean **compatibles con WooCommerce**. Estos son los más adecuados:

### 5.1 Astra (recomendado)

- **Descarga**: WordPress.org → Apariencia → Temas → Buscar "Astra".
- **Por qué encaja**: Ligero, hecho para WooCommerce, muchos inicios (starter templates), personalización de colores y tipografías sin código.
- **Cómo adaptar los mockups**:
  - Apariencia → Personalizar → Colores globales: Color primario **#D4AF37** (dorado), fondo de encabezado **#0B0B0B** (negro), acentos/links **#1F8A4D** (verde).
  - Header: menú sobre fondo negro, botón CTA en dorado.
  - Usar bloques de Gutenberg o Elementor para las secciones de Home (hero, beneficios, productos destacados, testimonios, CTA).

### 5.2 Kadence

- **Descarga**: WordPress.org → Temas → "Kadence".
- **Por qué encaja**: Constructor de header y footer incluido, colores globales, compatible WooCommerce, buen rendimiento.
- **Cómo adaptar**: En Personalizar → Colores de Kadence define negro, dorado y verde. Usa el header builder para logo + menú + botón "Ver tienda". Las secciones de la home se maquetan con Gutenberg o Kadence Blocks (gratis).

### 5.3 Blocksy

- **Descarga**: WordPress.org → Temas → "Blocksy".
- **Por qué encaja**: Muy personalizable, opciones de header/tienda, colores y tipografías.
- **Cómo adaptar**: Misma lógica: colores globales negro/dorado/verde, header oscuro, CTAs dorados, bloques para productos y contenido.

### 5.4 GeneratePress

- **Descarga**: WordPress.org → Temas → "GeneratePress".
- **Por qué encaja**: Muy ligero, WooCommerce compatible, colores y tipografía configurables.
- **Cómo adaptar**: Menos “visual” que Astra/Kadence pero suficiente para aplicar la paleta y la estructura de los mockups con Gutenberg o GenerateBlocks (plugin gratuito).

### 5.5 Storefront (WooCommerce oficial)

- **Descripción**: Tema oficial de WooCommerce, minimalista.
- **Por qué puede servir**: Si priorizas tienda simple y estable; la paleta se aplica vía Personalizar → Colores. Menos flexible para secciones complejas tipo “beneficios” o “testimonios”, pero válido para empezar.

---

## 6. Resumen de flujo recomendado

1. **Generar mockups** con una IA (Uizard o Framer en free) usando los prompts de la sección 3.
2. **Guardar capturas** por página (Home, Tienda, Producto, Blog, Sobre nosotros, Contacto).
3. **Instalar en WordPress** uno de los temas: **Astra** o **Kadence** (los que mejor encajan con el diseño propuesto).
4. **Configurar colores** en Personalizar: negro #0B0B0B, dorado #D4AF37, verde #1F8A4D.
5. **Maquetar** cada página siguiendo los mockups y el archivo **DISENO_FUNCIONAL.md**.

Con esto tendrás mockups generados por IA de forma gratuita, prompts listos por herramienta y temas WordPress gratuitos alineados con el diseño del sitio de café para Argentina y Colombia.
