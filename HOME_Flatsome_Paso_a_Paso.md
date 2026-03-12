## Página Inicio (Home) – Flatsome B2B Café

### 1. Crear la página y asignarla como inicio
- **Crear página**: `Páginas → Añadir nueva` → título `Inicio`.
- **Plantilla**: seleccionar plantilla de ancho completo (Full width si tu tema la tiene).
- **Asignar como portada**: `Ajustes → Lectura → Tu página de inicio muestra → Una página estática → Inicio`.

### 2. Configurar el header en Flatsome
- **Flatsome → Theme Options → Header**.
- Activar **Header transparente** solo si quieres que el hero “suba” debajo; si no, usar header normal con fondo negro.
- En **Header Layout** elegir una fila principal con 3 zonas: izquierda, centro, derecha.
- **Zona izquierda**: elemento `Logo`.
- **Zona centro**: elemento `Main Menu` con ítems: `Inicio, Tienda, Blog, Sobre nosotros, Contacto`.
- **Zona derecha**:
  - Ícono `Search`.
  - Ícono `Account`.
  - Ícono `Cart`.
  - Botón adicional tipo `Button` con texto **Ver tienda**, color fondo dorado, texto negro.
- Colores:
  - Fondo header: negro.
  - Texto menú: blanco; `hover` en dorado.
- Activar **Sticky header** si quieres que quede fijo al hacer scroll.

### 3. Hero principal
- Editar la página `Inicio` con **UX Builder**.
- Añadir una sección (`Section`) a pantalla casi completa.
- **Fondo**:
  - Tipo: `Background → Image`.
  - Subir foto oscura de café / barista.
  - Añadir `Overlay` negro con opacidad 40–60% para que el texto se lea bien.
- **Altura**: seleccionar `Large` o `Full height` (según se vea mejor).
- Dentro de la sección, añadir una **fila** (`Row`) con 2 columnas (60% izquierda, 40% derecha).
- En la **columna izquierda**:
  - Elemento `Text`:
    - H1: **“Café de especialidad para tu negocio”**.
    - Párrafo corto explicando que suministras café en grano y molido para oficinas, cafés y restaurantes.
  - Elemento `Buttons` con 2 botones:
    - Botón 1: **Ver catálogo** → enlazar a `/tienda/`, estilo `Fill`, color dorado.
    - Botón 2: **Hablar con un asesor** → link a WhatsApp/Contacto, estilo `Outline`, borde verde oscuro.
- En la **columna derecha**:
  - Puedes dejar una imagen de producto (elemento `Image`) o un pequeño slider con fotos de empaques.

### 4. Fila de beneficios B2B
- Añadir una nueva sección debajo del hero, fondo negro o muy oscuro.
- Dentro, añadir un `Row` de **4 columnas**.
- En cada columna usar un `Icon Box`:
  - Ícono minimal (envío, certificado, mayoreo, soporte).
  - Título corto: “Envío rápido B2B”, “Calidad certificada”, “Precios mayoristas”, “Soporte dedicado”.
  - Texto descriptivo de 1 línea.
- Colores:
  - Íconos en dorado o verde.
  - Títulos blancos, textos gris claro.

### 5. Sección “Nuestras soluciones de café”
- Nueva sección con fondo negro.
- Título centrado con elemento `Text`: **“Nuestras soluciones de café”**.
- Debajo, `Row` de **3 columnas**.
- En cada columna, un `Featured Box` o `Icon Box` con imagen:
  - Caja 1: “Café en grano”.
  - Caja 2: “Café molido”.
  - Caja 3: “Packs para oficinas”.
  - Cada caja con botón **Ver catálogo** (o “Ver productos”) → link a categoría correspondiente.
- Usar bordes suaves o sombras ligeras, botones dorados.

### 6. Productos destacados
- Nueva sección fondo negro o gris muy oscuro.
- Título centrado: **“Nuestros cafés destacados”**.
- Añadir elemento **`Products`** de Flatsome/WooCommerce:
  - Fuente: `Featured products` o `Best selling`.
  - Columnas: 3 o 4.
  - Mostrar botón **Agregar al carrito**, precio en dorado.
- Ajustar tipografías en `Flatsome → Theme Options → WooCommerce` para que botón de producto use color dorado y hover verde.

### 7. Sección “Cómo trabajamos con empresas”
- Sección con fondo negro y una franja o elementos en verde.
- Título centrado: **“Cómo trabajamos con empresas”**.
- `Row` de **3 columnas**, cada una con `Icon Box` o `Steps`:
  - Paso 1: “1. Solicitas tu catálogo”.
  - Paso 2: “2. Definimos volumen y frecuencia”.
  - Paso 3: “3. Recibes tu café de forma recurrente”.
- Íconos en dorado, texto blanco.

### 8. Testimonios
- Sección con fondo verde oscuro.
- Título: **“Lo que dicen nuestros clientes”**.
- Elemento `Testimonials` (o tres `Text`/`Icon Box` en columnas) con citas cortas de empresas.
- Nombre del cliente en dorado y texto en blanco.

### 9. CTA final
- Sección final con fondo negro.
- Contenido centrado:
  - Título: **“¿Listo para mejorar el café de tu negocio?”**.
  - Párrafo corto.
  - Botón grande dorado: **“Solicitar cotización B2B”** → enlazar a página de contacto.
- Asegurarse de que el botón tenga buena separación (padding) y contraste.

### 10. Versión móvil (responsive)
- En UX Builder, usar el toggle de **vista móvil**.
- Verificar:
  - Hero: las dos columnas se apilen (texto arriba, imagen abajo).
  - Icon Boxes: de 4 columnas pasar a 2 columnas o 1 según se vea mejor.
  - Botones: ancho mínimo 90% en móvil para que sean fáciles de pulsar.
- Ajustar márgenes/paddings por dispositivo usando las opciones de responsive de cada sección.

