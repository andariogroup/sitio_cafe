# Guía Paso a Paso: Crear Página de Inicio (Home) con Kadence + Gutenberg

## 📋 Índice
1. [Preparación Inicial](#preparación-inicial)
2. [Configurar Colores Globales en Kadence](#configurar-colores-globales)
3. [Configurar Header (Encabezado)](#configurar-header)
4. [Crear Página de Inicio](#crear-página-de-inicio)
5. [Sección 1: Hero (Banner Principal)](#sección-1-hero)
6. [Sección 2: Beneficios](#sección-2-beneficios)
7. [Sección 3: Productos Destacados](#sección-3-productos-destacados)
8. [Sección 4: Testimonios](#sección-4-testimonios)
9. [Sección 5: CTA Final](#sección-5-cta-final)
10. [Configurar Footer (Pie de Página)](#configurar-footer)
11. [Ajustes Finales y Publicación](#ajustes-finales)

---

## Preparación Inicial

### Paso 1.1: Verificar que tienes instalado
- ✅ WordPress (última versión)
- ✅ WooCommerce activo
- ✅ Tema Kadence activo
- ✅ Plugin Kadence Blocks (si no está, instálalo desde Plugins → Añadir nuevo → Buscar "Kadence Blocks")

### Paso 1.2: Acceder al Editor de WordPress
1. Ve a **Páginas** → **Todas las páginas** en el menú lateral izquierdo
2. Busca la página **"Inicio"** o **"Home"** (si existe)
3. Si no existe, crea una nueva página:
   - Clic en **"Añadir nueva"**
   - Título: **"Inicio"**
   - Clic en **"Editar con Gutenberg"** o simplemente empieza a escribir

---

## Configurar Colores Globales en Kadence

### Paso 2.1: Acceder a Personalización
1. Ve a **Apariencia** → **Personalizar** (o desde el admin, clic en **"Personalizar"** en la barra superior)
2. Se abrirá el panel de personalización de Kadence

### Paso 2.2: Configurar Paleta de Colores
1. En el menú izquierdo, busca **"Kadence"** → **"Colores"** o **"Global Colors"**
2. Configura los siguientes colores:

   **Color Primario (Primary):**
   - Código HEX: `#D4AF37` (Dorado)
   - Usa el selector de color o pega directamente el código

   **Color Secundario (Secondary):**
   - Código HEX: `#1F8A4D` (Verde)

   **Color de Fondo Oscuro:**
   - Código HEX: `#0B0B0B` (Negro)

   **Color de Texto:**
   - Código HEX: `#333333` (Gris oscuro para textos principales)

3. Guarda los cambios: Clic en **"Publicar"** (botón azul arriba a la derecha)

### Paso 2.3: Configurar Tipografía (Opcional pero Recomendado)
1. En el mismo panel de personalización, ve a **"Kadence"** → **"Tipografía"**
2. Configura:
   - **Fuente Principal**: Poppins o Montserrat (si no están, usa Inter o Open Sans)
   - **Tamaño Base**: 16px o 18px
3. Guarda los cambios

---

## Configurar Header (Encabezado)

### Paso 3.1: Acceder al Constructor de Header de Kadence
1. En **Apariencia** → **Personalizar**
2. Busca **"Kadence"** → **"Header Builder"** o **"Header"**
3. Si no ves esta opción, ve a **"Encabezado"** o **"Header"** en el menú de personalización

### Paso 3.2: Configurar Header Principal
1. **Estructura del Header:**
   - Clic en **"Añadir elemento"** o **"Add Row"**
   - Configura 3 columnas o usa el layout predeterminado

2. **Columna 1 - Logo:**
   - Clic en **"Logo"** o arrastra el elemento Logo
   - Sube tu logo (si no lo tienes, usa texto temporal)
   - Ajusta el tamaño si es necesario

3. **Columna 2 - Menú de Navegación:**
   - Clic en **"Menú"** o **"Navigation"**
   - Selecciona el menú principal (si no existe, créalo primero en **Apariencia** → **Menús**)
   - Menú debe incluir: Inicio, Tienda, Blog, Sobre nosotros, Contacto
   - Estilo: Horizontal, texto blanco sobre fondo negro

4. **Columna 3 - Botón CTA:**
   - Clic en **"Botón"** o **"Button"**
   - Texto: **"Ver tienda"**
   - Enlace: `/tienda/` o la URL de tu página de tienda
   - Color de fondo: **#D4AF37** (dorado)
   - Color de texto: **#0B0B0B** (negro) o blanco
   - Estilo: Relleno sólido

5. **Fondo del Header:**
   - Busca la opción **"Background"** o **"Fondo"**
   - Color de fondo: **#0B0B0B** (negro)
   - Opacidad: 100%

6. **Header Fijo (Sticky):**
   - Activa la opción **"Sticky Header"** o **"Header fijo"**
   - Esto hará que el header se quede fijo al hacer scroll

7. Guarda los cambios: **"Publicar"**

---

## Crear Página de Inicio

### Paso 4.1: Crear o Editar la Página
1. Ve a **Páginas** → **Todas las páginas**
2. Si existe "Inicio", edítala. Si no, crea una nueva:
   - **Título**: "Inicio"
   - **Plantilla**: "Página completa" o "Full Width" (si Kadence lo permite)
   - Clic en **"Editar"**

### Paso 4.2: Configurar Página como Home
1. Ve a **Ajustes** → **Lectura**
2. En **"Tu página de inicio muestra"**, selecciona **"Una página estática"**
3. En **"Página de inicio"**, selecciona **"Inicio"** (la que acabas de crear/editar)
4. Guarda los cambios

---

## Sección 1: Hero (Banner Principal)

### Paso 5.1: Añadir Bloque de Contenedor
1. En el editor de Gutenberg, clic en el botón **"+"** (Añadir bloque)
2. Busca y selecciona **"Row Layout"** o **"Container"** (de Kadence Blocks)
   - Si no aparece, usa **"Grupo"** o **"Group"** (bloque nativo de Gutenberg)

### Paso 5.2: Configurar Layout de 2 Columnas
1. Dentro del contenedor, busca el bloque **"Columnas"** o **"Columns"**
2. Selecciona **2 columnas** (50% / 50%)
3. O usa el bloque **"Row Layout"** de Kadence que permite configurar columnas directamente

### Paso 5.3: Columna Izquierda - Contenido de Texto
1. En la **columna izquierda**, añade estos bloques en orden:

   **Bloque 1: Título Principal**
   - Tipo: **"Título"** o **"Heading"**
   - Nivel: **H1**
   - Texto: **"Café de especialidad a tu casa en Argentina y Colombia"**
   - Estilo: Grande, negrita
   - Color: **#0B0B0B** (negro)

   **Bloque 2: Subtítulo**
   - Tipo: **"Párrafo"** o **"Paragraph"**
   - Texto: **"Descubre los mejores cafés de origen único, tostados artesanalmente y entregados frescos a tu puerta."**
   - Tamaño: Mediano
   - Color: Gris oscuro (#666666)

   **Bloque 3: Botón Principal**
   - Tipo: **"Botón"** o **"Button"** (de Kadence Blocks o nativo)
   - Texto: **"Ver tienda"**
   - Enlace: `/tienda/`
   - Estilo: Relleno sólido
   - Color de fondo: **#D4AF37** (dorado)
   - Color de texto: Negro o blanco
   - Tamaño: Grande

   **Bloque 4: Botón Secundario**
   - Tipo: **"Botón"**
   - Texto: **"Nuestra historia"**
   - Enlace: `/sobre-nosotros/`
   - Estilo: Outline (solo borde)
   - Color de borde: **#0B0B0B** (negro)
   - Color de texto: **#0B0B0B**

   **Bloque 5: Sellos de Confianza**
   - Tipo: **"Grupo"** o **"Row Layout"** (2 columnas pequeñas)
   - Columna 1:
     - Icono: ✓ o ícono de envío (usa bloque **"Icono"** de Kadence si está disponible)
     - Texto: **"Envíos AR y CO"**
   - Columna 2:
     - Icono: 🔒 o ícono de seguridad
     - Texto: **"Pagos seguros"**

### Paso 5.4: Columna Derecha - Imagen
1. En la **columna derecha**, añade:
   - Tipo: **"Imagen"** o **"Image"**
   - Sube una imagen de café de alta calidad (recomendado: 1200x800px mínimo)
   - Ajusta el tamaño: **Tamaño completo** o **Large**
   - Alineación: Centrada

### Paso 5.5: Ajustar Espaciado del Hero
1. Selecciona el contenedor principal del Hero
2. Busca las opciones de **"Espaciado"** o **"Spacing"**
3. Configura:
   - **Padding superior**: 80px o 100px
   - **Padding inferior**: 80px o 100px
   - **Padding lateral**: 40px
4. Fondo: Blanco (#FFFFFF)

---

## Sección 2: Beneficios

### Paso 6.1: Añadir Contenedor de Sección
1. Después del Hero, añade un nuevo bloque **"Row Layout"** o **"Grupo"**
2. Configura el fondo: Blanco o gris muy claro (#F8F8F8)

### Paso 6.2: Añadir Título de Sección
1. Dentro del contenedor, añade un **"Título"** (H2)
2. Texto: **"¿Por qué elegirnos?"** o **"Nuestros beneficios"**
3. Alineación: Centrada
4. Color: **#0B0B0B** (negro)
5. Espaciado inferior: 40px

### Paso 6.3: Crear Grid de 4 Columnas
1. Añade un bloque **"Columnas"** o **"Row Layout"** con **4 columnas** (25% cada una)

### Paso 6.4: Columna 1 - Origen Trazable
1. En la primera columna, añade:
   - **Icono**: 🌍 o ícono de mapa/mundo (usa bloque Icono de Kadence)
     - Color: **#1F8A4D** (verde) o **#D4AF37** (dorado)
     - Tamaño: 48px
   - **Título** (H3): **"Origen Trazable"**
     - Color: **#0B0B0B**
   - **Texto**: **"Conocemos el origen exacto de cada grano de café que ofrecemos."**
     - Color: Gris (#666666)

### Paso 6.5: Columna 2 - Tostado Reciente
1. En la segunda columna:
   - **Icono**: 🔥 o ícono de fuego/tostado
     - Color: **#D4AF37** (dorado)
   - **Título**: **"Tostado Reciente"**
   - **Texto**: **"Tostamos nuestros cafés bajo pedido para garantizar máxima frescura."**

### Paso 6.6: Columna 3 - Envíos Rápidos
1. En la tercera columna:
   - **Icono**: 🚚 o ícono de camión/envío
     - Color: **#1F8A4D** (verde)
   - **Título**: **"Envíos Rápidos"**
   - **Texto**: **"Entregas rápidas y seguras en Argentina y Colombia."**

### Paso 6.7: Columna 4 - Pagos Seguros
1. En la cuarta columna:
   - **Icono**: 🔒 o ícono de candado/seguridad
     - Color: **#1F8A4D** (verde)
   - **Título**: **"Pagos Seguros"**
   - **Texto**: **"Múltiples métodos de pago seguros y confiables."**

### Paso 6.8: Ajustar Espaciado de la Sección
1. Padding superior: 60px
2. Padding inferior: 60px
3. Padding lateral: 40px

---

## Sección 3: Productos Destacados

### Paso 7.1: Añadir Contenedor
1. Añade un nuevo **"Row Layout"** o **"Grupo"**
2. Fondo: Blanco

### Paso 7.2: Título de Sección
1. Añade un **"Título"** (H2)
2. Texto: **"Nuestros cafés más elegidos"**
3. Alineación: Centrada
4. Color: **#0B0B0B**
5. Espaciado inferior: 40px

### Paso 7.3: Añadir Productos de WooCommerce
1. Añade el bloque **"Productos destacados"** o **"Featured Products"** de WooCommerce
   - Si no aparece, busca **"WooCommerce"** en los bloques disponibles
   - O usa el bloque **"Productos"** → **"Productos destacados"**

2. Configuración:
   - **Columnas**: 3 o 4 (según el espacio)
   - **Límite**: 6 productos (o los que tengas)
   - **Ordenar por**: Más vendidos o Destacados

3. **Si no tienes productos aún:**
   - Ve a **Productos** → **Añadir nuevo**
   - Crea al menos 3-4 productos de prueba
   - Marca algunos como **"Destacados"** (checkbox en el editor del producto)

### Paso 7.4: Personalizar Estilo de Productos (Opcional)
1. Si Kadence permite personalizar el estilo de los productos:
   - Color del precio: **#D4AF37** (dorado)
   - Color del botón "Agregar al carrito": **#1F8A4D** (verde)
   - Esto puede requerir CSS personalizado (ver sección de ajustes finales)

### Paso 7.5: Espaciado
1. Padding superior: 60px
2. Padding inferior: 60px

---

## Sección 4: Testimonios

### Paso 8.1: Añadir Contenedor con Fondo Negro
1. Añade un **"Row Layout"** o **"Grupo"**
2. Configura el fondo: **#0B0B0B** (negro)

### Paso 8.2: Título de Sección
1. Añade un **"Título"** (H2)
2. Texto: **"Lo que dicen nuestros clientes"**
3. Alineación: Centrada
4. Color: **#D4AF37** (dorado) o blanco
5. Espaciado inferior: 40px

### Paso 8.3: Crear Grid de Testimonios
1. Añade un bloque **"Columnas"** con **3 columnas** (33% cada una)

### Paso 8.4: Testimonio 1
1. En la primera columna:
   - **Cita o Texto destacado**: 
     - Texto: **"El mejor café que he probado. Fresco, aromático y con un sabor increíble."**
     - Estilo: Cursiva o bloque de cita
     - Color: Blanco (#FFFFFF)
   - **Nombre**: **"— María González, Buenos Aires"**
     - Color: **#D4AF37** (dorado)
     - Estilo: Negrita

### Paso 8.5: Testimonio 2
1. En la segunda columna:
   - **Cita**: **"Envío rápido y el café llegó en perfecto estado. ¡Altamente recomendado!"**
   - **Nombre**: **"— Carlos Rodríguez, Bogotá"**

### Paso 8.6: Testimonio 3
1. En la tercera columna:
   - **Cita**: **"La calidad es excepcional. Ya soy cliente frecuente y no puedo estar más contento."**
   - **Nombre**: **"— Ana Martínez, Medellín"**

### Paso 8.7: Espaciado
1. Padding superior: 80px
2. Padding inferior: 80px
3. Padding lateral: 40px

---

## Sección 5: CTA Final

### Paso 9.1: Añadir Contenedor con Fondo Verde
1. Añade un **"Row Layout"** o **"Grupo"**
2. Fondo: **#1F8A4D** (verde)

### Paso 9.2: Contenido Centrado
1. Añade un bloque de **"Columnas"** con **1 columna** centrada
2. O simplemente centra el contenido

### Paso 9.3: Texto y Botón
1. **Título** (H2):
   - Texto: **"¿Listo para descubrir tu café perfecto?"**
   - Color: Blanco (#FFFFFF)
   - Alineación: Centrada
   - Espaciado inferior: 20px

2. **Texto descriptivo** (opcional):
   - Texto: **"Explora nuestra selección de cafés de especialidad y encuentra tu favorito."**
   - Color: Blanco con opacidad 90%
   - Alineación: Centrada
   - Espaciado inferior: 30px

3. **Botón CTA**:
   - Texto: **"Ir a la tienda"**
   - Enlace: `/tienda/`
   - Estilo: Relleno sólido
   - Color de fondo: **#D4AF37** (dorado)
   - Color de texto: Negro o blanco
   - Tamaño: Grande
   - Alineación: Centrada

### Paso 9.4: Espaciado
1. Padding superior: 80px
2. Padding inferior: 80px
3. Padding lateral: 40px

---

## Configurar Footer (Pie de Página)

### Paso 10.1: Acceder al Constructor de Footer
1. Ve a **Apariencia** → **Personalizar**
2. Busca **"Kadence"** → **"Footer Builder"** o **"Footer"**

### Paso 10.2: Configurar Footer
1. **Fondo**: **#0B0B0B** (negro)

2. **Estructura** (3-4 columnas):
   - **Columna 1**: Logo y descripción breve
   - **Columna 2**: Enlaces rápidos (Sobre nosotros, Tienda, Blog, Contacto)
   - **Columna 3**: Información de contacto (Email, Teléfono)
   - **Columna 4**: Redes sociales (iconos de Facebook, Instagram, etc.)

3. **Color de texto**: Blanco (#FFFFFF) o gris claro
4. **Color de enlaces**: Blanco o **#D4AF37** (dorado) al pasar el mouse

5. Guarda los cambios: **"Publicar"**

---

## Ajustes Finales y Publicación

### Paso 11.1: Revisar la Página Completa
1. Clic en **"Vista previa"** en el editor
2. Revisa cada sección:
   - ✅ Hero se ve bien en móvil y escritorio
   - ✅ Colores son correctos (#0B0B0B, #D4AF37, #1F8A4D)
   - ✅ Espaciado es consistente
   - ✅ Botones funcionan correctamente
   - ✅ Imágenes se ven nítidas

### Paso 11.2: Ajustes Responsive (Móvil)
1. En el editor, usa el botón de **"Vista previa"** → **"Móvil"**
2. Verifica que:
   - Las columnas se apilan correctamente en móvil
   - Los textos son legibles
   - Los botones son fáciles de tocar
   - Las imágenes se adaptan bien

### Paso 11.3: CSS Personalizado (Opcional - Avanzado)
Si necesitas ajustes de estilo más específicos:

1. Ve a **Apariencia** → **Personalizar** → **CSS adicional** o **"Additional CSS"**
2. Añade código CSS personalizado si es necesario (por ejemplo, para colores de botones de productos)

### Paso 11.4: Publicar la Página
1. En el editor de la página, clic en **"Publicar"** o **"Actualizar"**
2. Si es la primera vez, WordPress te pedirá confirmación
3. Clic en **"Publicar"** de nuevo

### Paso 11.5: Verificar en el Sitio
1. Visita tu sitio web (la URL principal)
2. La página de inicio debería mostrar todas las secciones creadas
3. Prueba los enlaces y botones

---

## 🎨 Paleta de Colores de Referencia

- **Negro**: `#0B0B0B` (Header, Footer, Títulos principales)
- **Dorado**: `#D4AF37` (Botones principales, Precios, Acentos)
- **Verde**: `#1F8A4D` (Botones secundarios, Badges, CTAs secundarios)
- **Blanco**: `#FFFFFF` (Fondos de secciones claras)
- **Gris claro**: `#F8F8F8` (Fondos alternativos)
- **Gris oscuro**: `#666666` (Textos secundarios)

---

## 📝 Notas Importantes

1. **Kadence Blocks**: Si no ves algunos bloques mencionados, asegúrate de tener instalado el plugin **Kadence Blocks** (gratis)

2. **Imágenes**: Usa imágenes de alta calidad (mínimo 1200px de ancho para el Hero)

3. **Productos**: Asegúrate de tener productos creados en WooCommerce antes de añadir la sección de productos destacados

4. **Menús**: Crea el menú principal antes de configurar el header (Apariencia → Menús)

5. **Guardar Cambios**: Recuerda guardar/publicar los cambios tanto en la página como en Personalizar

---

## 🆘 Solución de Problemas Comunes

### Problema: No veo los bloques de Kadence
**Solución**: Instala el plugin "Kadence Blocks" desde Plugins → Añadir nuevo

### Problema: Los colores no se aplican correctamente
**Solución**: Verifica que guardaste los cambios en Personalizar → Publicar

### Problema: El header no se ve negro
**Solución**: Ve a Personalizar → Header → Background y configura el color #0B0B0B

### Problema: Los productos no aparecen
**Solución**: Asegúrate de tener productos creados y marcados como "Destacados" en WooCommerce

### Problema: La página no se muestra como home
**Solución**: Ve a Ajustes → Lectura y configura "Inicio" como página estática

---

## ✅ Checklist Final

Antes de considerar la página completa, verifica:

- [ ] Header configurado con logo, menú y botón CTA dorado
- [ ] Hero con imagen y contenido de texto
- [ ] Sección de beneficios con 4 columnas e iconos
- [ ] Productos destacados mostrando correctamente
- [ ] Testimonios con fondo negro
- [ ] CTA final con fondo verde
- [ ] Footer configurado con fondo negro
- [ ] Colores correctos en todas las secciones
- [ ] Responsive funciona bien en móvil
- [ ] Todos los enlaces funcionan
- [ ] Página publicada y visible en el sitio

---

¡Listo! Con esta guía deberías poder crear una página de inicio profesional con Kadence + Gutenberg. Si tienes dudas en algún paso específico, avísame y te ayudo con más detalle.
