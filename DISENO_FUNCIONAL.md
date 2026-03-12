## Diseño funcional – Sitio web café B2C (Argentina y Colombia)

### 1. Contexto y objetivos

- **Tipo de negocio**: Venta de café B2C (consumidor final).
- **Mercados objetivo iniciales**: Argentina y Colombia.
- **Plataforma recomendada**: WordPress + WooCommerce.

**Objetivos principales del sitio**
- **Vender café online** (productos físicos) de forma clara y sencilla.
- Construir **marca** (historia, propósito, confianza).
- Generar **tráfico orgánico** a través de un **blog** sobre café.
- Facilitar la **expansión futura** a suscripciones, accesorios y otros países.

---

## 2. Mapa general del sitio (arquitectura de información)

- **Inicio** (`/`)
- **Tienda** (`/tienda`)
  - Categorías de producto
  - Plantilla de página de producto
- **Suscripción de café** (opcional, pensado para crecer)
- **Blog** (`/blog`)
  - Listado de artículos
  - Página de artículo individual
- **Sobre la marca** (`/sobre-nosotros`)
- **Cómo comprar / Preguntas frecuentes** (`/como-comprar` o `/preguntas-frecuentes`)
- **Envíos y devoluciones** (`/envios-y-devoluciones`)
- **Contacto** (`/contacto`)
- **Mi cuenta** (`/mi-cuenta`) – WooCommerce
- **Carrito** (`/carrito`) – WooCommerce
- **Finalizar compra** (`/finalizar-compra`) – WooCommerce

---

## 3. Página de Inicio (Home)

### 3.1. Hero principal (above the fold)

**Objetivo**: Explicar rápidamente qué se ofrece, para quién y por qué es diferente.

**Elementos**
- Imagen de fondo: taza de café / granos / cafetal.
- **Título principal sugerido**:
  - “Café de especialidad, directo a tu casa en Argentina y Colombia”
- **Subtítulo**:
  - “Granos seleccionados de origen latinoamericano, tostados en pequeños lotes para máxima frescura.”
- **Llamados a la acción (CTA)**:
  - CTA principal: **“Ver tienda”** → `/tienda`
  - CTA secundario: **“Descubrir nuestra historia”** → `/sobre-nosotros`
- Sello de confianza:
  - “Envíos a todo Argentina y Colombia”
  - “Pagos 100% seguros”

### 3.2. Beneficios clave (3–4 columnas)

**Objetivo**: Responder “¿por qué comprarte a ti y no a otros?”.

**Bloques sugeridos**
- **Origen trazable**
  - Texto: “Conocés el origen de cada lote de café que llega a tu taza.”
- **Tostado reciente**
  - Texto: “Tostamos en pequeños lotes para que recibas siempre café fresco.”
- **Envíos ágiles**
  - Texto: “Despachos en 24–48 horas en principales ciudades de Argentina y Colombia.”
- **Pagos seguros**
  - Texto: “Pagos con tarjeta, billeteras y transferencias locales según el país.”

### 3.3. Productos destacados

**Objetivo**: Llevar rápido al usuario a comprar.

- Título: “Nuestros cafés más elegidos”
- Grid de 3–6 productos (bloque de WooCommerce):
  - Imagen
  - Nombre
  - Precio
  - Descripción breve (1–2 líneas)
  - Botón: **“Agregar al carrito”** o **“Ver detalle”**
- Opcional: pestañas o filtros rápidos:
  - `Blends | Origen único | Suscripción`

### 3.4. Sección “Para cada momento”

**Objetivo**: Mostrar usos / contextos de consumo.

Tres bloques sugeridos:
- **Para tus mañanas**
  - Enlace a categoría de cafés suaves/desayuno.
- **Para tu oficina**
  - Enlace a paquetes grandes / suscripciones.
- **Para regalar**
  - Enlace a kits y combos de regalo.

### 3.5. Blog destacado

**Objetivo**: Aportar valor educativo y trabajar el SEO.

- Título: “Aprendé más sobre café”
- Mostrar últimos 3 artículos del blog:
  - Imagen destacada
  - Título
  - Extracto corto
  - Botón “Leer más”
- Botón global: **“Ver todos los artículos”** → `/blog`

### 3.6. Testimonios y confianza

- Título: “Lo que dicen quienes ya probaron nuestro café”
- 3–5 testimonios con:
  - Nombre o iniciales
  - Ciudad (ej.: Buenos Aires, Bogotá)
  - Reseña corta (1–2 frases)
- Sellos de confianza:
  - “+X pedidos entregados en Argentina y Colombia”
  - Futuro: logos de medios, reseñas o partners.

### 3.7. CTA final

**Objetivo**: Reforzar la acción de compra o suscripción.

- Bloque de ancho completo con fondo:
  - Texto: “Probá hoy un café que hace la diferencia.”
  - Botones:
    - **“Ir a la tienda”**
    - **“Suscribirme mensualmente”** (si hay suscripción)

---

## 4. Sección Tienda

### 4.1. Página de Tienda (catálogo)

- URL sugerida: `/tienda`
- Mostrar:
  - Barra de filtros / orden:
    - Orden por: `Más vendidos`, `Precio más bajo`, `Precio más alto`, `Novedades`.
  - Filtros:
    - Tipo de producto: `En grano`, `Molido`, `Cápsulas` (si aplica)
    - Intensidad: `Suave`, `Medio`, `Intenso`
    - Origen: `Colombia`, `Brasil`, `Centroamérica`, `Blends`, etc.

### 4.2. Categorías de producto recomendadas

- `Café en grano`
- `Café molido`
- `Cápsulas / monodosis` (si aplica)
- `Ediciones especiales` (microlotes, orígenes limitados)
- `Kits y regalos`
- `Accesorios` (prensa francesa, filtros, tazas, etc., si se venden)

### 4.3. Plantilla de página de producto

**Elementos clave**
- Galería de imágenes:
  - Paquete del producto
  - Granos de café
  - Café servido en taza
- Información principal:
  - Nombre del producto
  - Precio (ver sección de monedas más abajo)
  - Variaciones:
    - Tamaño: `250g`, `500g`, `1kg`
    - Tipo: `En grano` / `Molido` (molido para espresso, filtro, etc.)
- Controles:
  - Selector de cantidad
  - Botón **“Añadir al carrito”**
- Descripción corta:
  - 1–3 frases de resumen.
- Descripción detallada:
  - Origen (país, región, finca si aplica)
  - Proceso (lavado, natural, honey, etc.)
  - Notas de sabor (chocolate, frutos secos, cítricos…)
  - Altura, variedad de café.
- Información adicional:
  - Envíos (plazos, zonas de cobertura para AR y CO)
  - Preparación recomendada.
- Reseñas / valoraciones:
  - Sistema de estrellas y comentarios de clientes.

---

## 5. Suscripción de café (opcional pero recomendable)

### 5.1. Página de Suscripción

- URL: `/suscripcion-cafe` o similar.
- Objetivo: fomentar ingresos recurrentes.

**Contenido**
- Explicación breve:
  - “Recibí café fresco todos los meses sin preocuparte por el stock.”
- Beneficios:
  - Descuento frente a la compra individual.
  - Envío automático.
  - Posibilidad de variar cafés según tu gusto.

### 5.2. Planes sugeridos

- **Plan Casa**
  - 250 g / mes
- **Plan Pareja**
  - 500 g / mes
- **Plan Oficina**
  - 1 kg / mes

Cada plan puede implementarse como producto tipo **suscripción** (requiere plugin de suscripciones WooCommerce).

---

## 6. Blog

### 6.1. Página de listado de blog

- URL: `/blog`
- Elementos:
  - Listado de artículos con:
    - Imagen destacada
    - Título
    - Extracto
    - Fecha y categoría
  - Paginación.

**Categorías de contenido sugeridas**
- `Guías de preparación`
- `Origen y productores`
- `Cultura cafetera`
- `Recetas con café`

### 6.2. Página de artículo individual

- Encabezado:
  - Título del artículo
  - Imagen hero (opcional)
- Cuerpo:
  - Estructurado con subtítulos (H2, H3)
  - Listas, citas y recursos visuales.
- Bloque de recomendación:
  - “Productos recomendados” (cafés relacionados con el tema del artículo).
- Compartir:
  - Botones para redes sociales (Instagram, Facebook, X, etc.).

---

## 7. Páginas de marca y soporte

### 7.1. Sobre la marca (`/sobre-nosotros`)

**Objetivo**: Generar confianza y conexión emocional.

Contenido recomendado:
- Historia de la marca (cómo nació, por qué el café).
- Relación con productores / origen del café.
- Misión, visión y valores.
- Fotos:
  - Equipo
  - Campos de café
  - Proceso de tostado.
- CTA suave:
  - Botón: **“Conocé nuestros cafés”** → `/tienda`

### 7.2. Cómo comprar / Preguntas frecuentes (`/como-comprar` o `/preguntas-frecuentes`)

Formato: página de tipo **FAQ**, con bloques plegables.

Temas clave:
- Métodos de pago disponibles:
  - Para Argentina (ej. tarjetas locales, transferencias, etc.)
  - Para Colombia (tarjetas, PSE, etc.)
- Envíos:
  - Zonas de cobertura
  - Tiempos aproximados
  - Costos (o enlace a tabla de envíos).
- Devoluciones y cambios:
  - Políticas en caso de producto dañado o error.
- Preguntas sobre:
  - Diferencias entre café en grano y molido.
  - Conservación del café.
  - Recomendaciones de preparación.

### 7.3. Envíos y devoluciones (`/envios-y-devoluciones`)

Página más formal y detallada:
- Políticas de envío diferenciadas si es necesario:
  - **Argentina**:
    - Empresas de logística principales.
    - Tiempos promedio (ej. 2–5 días hábiles).
  - **Colombia**:
    - Empresas de logística.
    - Tiempos promedio.
- Política de devoluciones:
  - Plazos para reclamos.
  - Casos aceptados (producto dañado, error de producto, etc.).
  - Procedimiento (contacto, fotos, tiempos de respuesta).

### 7.4. Contacto (`/contacto`)

Elementos:
- Formulario (nombre, email, mensaje; opcional teléfono).
- Correo electrónico de atención al cliente.
- WhatsApp o teléfono (si se desea).
- Dirección física o ciudad de referencia (si aplica).
- Horarios de atención.

---

## 8. Footer (pie de página)

### 8.1. Estructura recomendada

4 columnas:

- **Columna 1 – Marca**
  - Logo
  - Eslogan corto (ej.: “Café de especialidad, tostado en lotes pequeños.”)

- **Columna 2 – Navegación**
  - Inicio
  - Tienda
  - Blog
  - Sobre nosotros

- **Columna 3 – Soporte**
  - Cómo comprar / Preguntas frecuentes
  - Envíos y devoluciones
  - Contacto

- **Columna 4 – Redes sociales**
  - Enlaces a Instagram, Facebook, TikTok (u otras).

### 8.2. Franja inferior

- Derechos de autor (© Año + Nombre de la marca).
- Datos legales mínimos:
  - Razón social
  - CUIT / NIT según corresponda.

---

## 9. Consideraciones para Argentina y Colombia

### 9.1. Moneda y precios

Opciones posibles:
- **Opción 1: Una sola moneda principal** (ej. USD) y aclarar condiciones por país.
- **Opción 2: Multimoneda** con WooCommerce (requiere plugin):
  - Mostrar ARS para usuarios de Argentina.
  - Mostrar COP para usuarios de Colombia.

Recomendación funcional:
- Definir a priori:
  - Moneda base interna.
  - Si se manejarán precios diferenciados por país o una referencia común.

### 9.2. Métodos de pago

Definir proveedores de pago que:
- Permitan operar en Argentina y/o Colombia.
- Ofrezcan tarjetas locales y/o billeteras digitales.

En el diseño funcional:
- En el checkout deben verse:
  - Métodos de pago claros para cada país.
  - Mensajes de confianza (pagos seguros, cifrado, etc.).

---

## 10. Resumen

Este documento define un **diseño funcional completo** para un sitio web de venta de café B2C con:
- **Estructura de páginas clara**
- **Home orientada a conversión**
- **Tienda y fichas de producto optimizadas**
- **Blog para fortalecer la marca y el SEO**
- **Páginas de soporte y confianza (FAQs, envíos, devoluciones, contacto)**
- **Consideraciones específicas para operar en Argentina y Colombia**

Sobre esta base, se puede:
- Configurar WordPress + WooCommerce.
- Elegir un tema adecuado.
- Maquetar cada sección con el editor visual siguiendo estas especificaciones.

