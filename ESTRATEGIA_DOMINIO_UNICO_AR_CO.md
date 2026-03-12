## Estrategia de dominio único para Argentina y Colombia

### 1. Decisión principal

- **Modelo recomendado**: **un solo dominio global** (ejemplo: `tumarca.com`).  
- **Países objetivo iniciales**: Argentina y Colombia.  
- **Motivos**:
  - Menos complejidad técnica (un solo WordPress + WooCommerce).
  - Menos costos y mantenimiento.
  - Toda la autoridad SEO se concentra en un dominio.
  - Facilita la gestión del blog y del catálogo de productos.

---

## 2. Organización de contenido dentro de un solo dominio

### 2.1 Páginas “globales”

Páginas que sirven igual para ambos países (pueden mencionar a los dos en el texto):

- `https://tumarca.com/` → Home.  
- `/tienda/` → catálogo general.  
- `/blog/` → blog de café.  
- `/sobre-nosotros/` → historia, misión, visión.  
- `/contacto/` → formulario y datos de contacto generales.  

En estas páginas se puede:

- Mencionar en el texto que se vende y envía a **Argentina y Colombia**.
- Usar ejemplos y testimonios de ambos países.

### 2.2 Páginas específicas por país

Crear páginas dedicadas a la logística y condiciones de cada país:

- `/envios-argentina/`  
- `/envios-colombia/`

Contenido de estas páginas:

- Métodos de envío usados en ese país.
- Tiempos estimados por región/ciudad.
- Costos de envío o reglas de envío gratis.
- Particularidades (aduanas, zonas remotas, etc. si aplican).

Opcionalmente:

- `/pagos-argentina/`  
- `/pagos-colombia/`  
  - Si las condiciones de pago, cuotas o medios disponibles son muy distintos.

En las páginas globales (ej. Home, Cómo comprar) se pueden colocar enlaces claros:

- “Ver política de envíos para Argentina” → `/envios-argentina/`
- “Ver política de envíos para Colombia” → `/envios-colombia/`

---

## 3. Monedas y precios dentro del mismo dominio

### 3.1 Moneda base

- Elegir una **moneda base interna** para WooCommerce (ejemplo: USD, ARS o COP).  
- A partir de esa moneda, usar un **plugin multi-moneda** para mostrar:
  - ARS para usuarios de Argentina.
  - COP para usuarios de Colombia.

### 3.2 Comportamiento recomendado

- Detectar país aproximado por IP o permitir al usuario elegir manualmente en un selector:
  - Selector en la parte superior o en el header:  
    - “Argentina (ARS)”  
    - “Colombia (COP)”
- Mostrar precios, carrito y checkout siempre en la moneda elegida.

---

## 4. SEO con dominio único para varios países

### 4.1 SEO general

- Todo el contenido principal está en **español**, lo que es válido para ambos países.  
- Ajustes recomendados:
  - En **Google Search Console**, usar la opción de segmentación por país solo si el sitio se dirige principalmente a uno.  
  - En tu caso, al ser **Argentina + Colombia**, es mejor dejarlo **no segmentado** y usar contenido local en páginas específicas.

### 4.2 SEO local por país

- Usar contenido específico en:
  - `/envios-argentina/` con palabras clave relacionadas a envíos en Argentina.  
  - `/envios-colombia/` con palabras clave relacionadas a envíos en Colombia.  
- Incluir en el texto:
  - Nombres de ciudades relevantes (Buenos Aires, Córdoba, Rosario, Bogotá, Medellín, etc.) donde tenga más sentido.  
- Conseguir enlaces (backlinks) desde sitios de cada país más adelante (blogs, medios, reseñas).

---

## 5. Blog orientado a ambos países

- Mantener un solo **blog global** en español:
  - `/blog/` → listado.  
  - `/blog/titulo-del-articulo/` → posts.
- Tipos de artículos:
  - Contenido general sobre café: preparación, métodos, origen, tips.
  - Publicaciones específicas si interesa:
    - Ej.: “Dónde comprar buen café en Buenos Aires y Bogotá”  
    - En esos casos, mencionar explícitamente ciudades de AR y CO.

El blog ayuda a:

- Atraer tráfico orgánico general (usuarios que buscan información sobre café).
- Fortalecer la marca en ambos países sin duplicar contenidos ni webs.

---

## 6. Experiencia de usuario por país

### 6.1 Selector de país/moneda

- Widget visible (por ejemplo, en el header o muy arriba) que permita elegir:
  - “Argentina (ARS)”
  - “Colombia (COP)”
- Al elegir país:
  - Ajustar moneda mostrada.
  - Mostrar mensajes y enlaces relevantes (ej. banners de envío para ese país).

### 6.2 Mensajes y banners

- En la Home:
  - Banners condicionales (si se puede) según país:
    - Usuarios de Argentina: “Envíos a todo el país desde X ARS”.  
    - Usuarios de Colombia: “Envíos a todo el país desde X COP”.  
- En el checkout:
  - Campos de dirección adecuados para cada país.  
  - Medios de pago configurados según disponibilidad en AR o CO.

---

## 7. Cuándo considerar dominios separados en el futuro

Aunque el dominio único es la mejor opción para empezar, se podría pensar en dominios por país (`.com.ar`, `.com.co`) si:

- La marca crece mucho y necesita:
  - Campañas y mensajes **totalmente diferenciados** por país.
  - Equipos locales de marketing y soporte en cada mercado.
- Hay requisitos legales muy distintos que recomienden separar sitios.

En ese caso:

- El dominio global actual (`tumarca.com`) se podría mantener como:
  - Sitio “corporativo” o **hub** que dirija a:
    - `tumarca.com.ar` (Argentina)  
    - `tumarca.com.co` (Colombia)

---

## 8. Resumen de la estrategia

- Usar **un solo dominio global** (ej. `tumarca.com`) para Argentina y Colombia.  
- Organizar rutas así:
  - Páginas globales: Home, Tienda, Blog, Sobre nosotros, Contacto.  
  - Páginas específicas por país: `/envios-argentina/`, `/envios-colombia/` (y opcionalmente `/pagos-argentina/`, `/pagos-colombia/`).  
- Implementar:
  - Multi-moneda (ARS y COP) con plugin WooCommerce.  
  - Selector visible de país/moneda.  
- Usar el blog global para atraer tráfico de ambos países y reforzar la marca.  

Esta estrategia ofrece un buen equilibrio entre **simplicidad técnica**, **coste**, **SEO** y **experiencia de usuario** para empezar fuerte en Argentina y Colombia con una sola web.

