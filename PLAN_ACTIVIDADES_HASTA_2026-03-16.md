## Plan de actividades hasta el 16/03/2026 – Sitio café B2C (WordPress + WooCommerce)

### 1. Fase 1 – Infraestructura y base técnica (Semana 1)

1. **Dominio y hosting**
   1.1. Definir y comprar un **único dominio global** para Argentina y Colombia (ej. `.com`).  
   1.2. Contratar hosting gestionado WordPress (con SSL y backups).  
   1.3. Apuntar DNS del dominio al hosting.

2. **Instalación inicial de WordPress**
   2.1. Instalar WordPress (si el hosting no lo trae preinstalado).  
   2.2. Crear usuario administrador seguro (contraseña fuerte, correo válido).  
   2.3. Configurar ajustes básicos:
   - Idioma: Español.
   - Zona horaria correcta.
   - Enlaces permanentes: “Nombre de la entrada”.

3. **Tema y maquetador**
   3.1. Instalar y activar un tema ligero (Astra / Kadence / Blocksy / GeneratePress).  
   3.2. Decidir maquetador principal:
   - Editor de bloques (Gutenberg + bloques avanzados) **o**
   - Elementor (u otro builder visual).  
   3.3. Instalar el maquetador elegido (si aplica).

---

### 2. Fase 2 – Plugins clave y configuración inicial (Semana 1–2)

4. **E‑commerce (WooCommerce)**
   4.1. Instalar y activar el plugin **WooCommerce**.  
   4.2. Ejecutar asistente de configuración:
   - País base y dirección fiscal.  
   - Moneda base.  
   - Impuestos generales.  
   - Creación automática de páginas: tienda, carrito, finalizar compra, mi cuenta.

5. **Rendimiento, seguridad y SEO**
   5.1. Instalar y activar plugin SEO (**Yoast SEO** o **Rank Math**).  
   5.2. Instalar y activar plugin de caché (**WP Rocket** o **LiteSpeed Cache** según el servidor).  
   5.3. Instalar y activar optimizador de imágenes (**ShortPixel / Imagify / Smush**).  
   5.4. Instalar y activar plugin de seguridad (**Wordfence / iThemes Security**).  
   5.5. Hacer configuración básica guiada de cada plugin (asistentes iniciales).

6. **Formularios y email marketing**
   6.1. Instalar plugin de formularios (**WPForms Lite**, Contact Form 7 o similar).  
   6.2. Elegir proveedor de email marketing (Mailchimp / Brevo / MailerLite, etc.).  
   6.3. Instalar plugin de integración (por ejemplo **Mailchimp for WooCommerce**).  

---

### 3. Fase 3 – Estructura de páginas y diseño (Semana 2)

7. **Crear estructura de páginas principales**
   7.1. Crear páginas:
   - Inicio  
   - Tienda  
   - Blog  
   - Sobre nosotros  
   - Cómo comprar / Preguntas frecuentes  
   - Envíos y devoluciones (global)  
   - Envíos específicos por país: `/envios-argentina/` y `/envios-colombia/`  
   - (Opcional) páginas de pagos por país: `/pagos-argentina/` y `/pagos-colombia/`  
   - Contacto  

8. **Menús y navegación**
   8.1. Crear menú principal con las páginas clave.  
   8.2. Asignar menú al header.  
   8.3. Añadir enlaces básicos en el footer (Sobre nosotros, Tienda, Blog, Contacto, Envíos, FAQ).

9. **Maquetación según “DISENO_FUNCIONAL.md”**
   9.1. Home:
   - Hero (mensaje principal + CTA “Ver tienda”).  
   - Sección de beneficios.  
   - Productos destacados.  
   - Bloque del blog.  
   - Testimonios.  
   - CTA final.  
   9.2. Sobre nosotros:
   - Historia de la marca.  
   - Misión, visión, valores.  
   - Fotos del equipo / procesos.  
   9.3. Cómo comprar / Preguntas frecuentes:
   - Listado de preguntas y respuestas organizadas por tema.  
   9.4. Envíos y devoluciones:
   - Políticas separadas o claras para Argentina y Colombia.  
   9.5. Contacto:
   - Formulario de contacto.  
   - Email y, si aplica, WhatsApp/teléfono.  

---

### 4. Fase 4 – Catálogo de productos y comercio (Semana 2–3)

10. **Definir catálogo inicial**
    10.1. Elegir lista de productos (ej. 5–10 cafés + 1–2 kits/regalos).  
    10.2. Definir categorías:
    - Café en grano.  
    - Café molido.  
    - Ediciones especiales.  
    - Kits y regalos.  
    - Accesorios (si aplica).  

11. **Crear productos en WooCommerce**
    11.1. Crear categorías en WooCommerce según definición.  
    11.2. Para cada producto:
    - Nombre.  
    - Imágenes del producto.  
    - Descripción corta y larga.  
    - Precio y variaciones (gramaje, tipo de molienda).  
    - Stock y categoría.  

12. **Configurar pagos y envíos**
    12.1. Configurar pasarela(s) de pago seleccionadas para Argentina y Colombia.  
    12.2. Definir zonas de envío:
    - Zonas y tarifas para Argentina.  
    - Zonas y tarifas para Colombia.  
    12.3. Crear métodos de envío (tarifa fija, envío gratis, retiro en punto, etc.).  
    12.4. Realizar al menos **1 pedido de prueba** (en modo test si la pasarela lo permite).

---

### 5. Fase 5 – Contenido del blog y SEO on‑page (Semana 3)

13. **Crear entradas de blog iniciales (3–5 artículos)**
    13.1. Redactar artículos sobre:
    - Preparación de café en casa.  
    - Diferencias entre café en grano y molido.  
    - Qué es el café de especialidad, etc.  
    13.2. Publicar cada post con:
    - Título claro y atractivo.  
    - Subtítulos (H2/H3).  
    - Imágenes optimizadas.  
    - Enlaces a productos o categorías relevantes.  

14. **Aplicar SEO on‑page básico**
    14.1. Revisar con el plugin SEO:
    - Títulos y meta descripciones de:  
      - Home  
      - Tienda  
      - Categorías principales  
      - Sobre nosotros  
      - Contacto  
    14.2. Comprobar que las URLs son limpias y descriptivas.  

15. **Configurar Search Console y sitemaps**
    15.1. Crear propiedad del sitio en **Google Search Console**.  
    15.2. Enviar el sitemap XML generado por el plugin SEO.  
    15.3. Verificar que no haya errores de cobertura/índice.

---

### 6. Fase 6 – Rendimiento, analítica y pruebas (Semana 3–4)

16. **Optimización de rendimiento**
    16.1. Ajustar opciones del plugin de caché (sin romper diseño):  
    - Caché de páginas.  
    - Minificación/combinar CSS/JS (probar y revisar).  
    - Lazy load de imágenes.  
    16.2. Comprobar velocidad en PageSpeed Insights (móvil y escritorio).

17. **Analítica**
    17.1. Configurar **Google Analytics 4 (GA4)** en el sitio.  
    17.2. Verificar que se registran visitas y páginas vistas.  
    17.3. (Opcional) Añadir **Meta Pixel** para campañas en Facebook/Instagram.

18. **Pruebas funcionales completas**
    18.1. Probar flujo de compra completo:  
    - Navegar desde Home a un producto, añadir al carrito, finalizar compra.  
    18.2. Probar registro e inicio de sesión en “Mi cuenta”.  
    18.3. Probar formulario de contacto (ver que llegan los emails).  
    18.4. Revisar la visualización en dispositivos móviles y escritorio.

---

### 7. Fase 7 – Ajustes finales y lanzamiento (semana previa al 16/03)

19. **Revisión de contenidos**
    19.1. Revisar ortografía y redacción en todas las páginas.  
    19.2. Verificar coherencia de tono de marca.  
    19.3. Ajustar textos específicos para Argentina y Colombia (envíos, ejemplos, moneda, etc.).

20. **Activar modo producción en pagos**
    20.1. Pasar pasarelas de pago de modo prueba/sandbox a modo real.  
    20.2. Verificar configuración de notificaciones de pago y correos de WooCommerce.

21. **Pedidos de prueba reales**
    21.1. Realizar 1–2 pedidos reales de bajo importe para comprobar todo el flujo:  
    - Pago real.  
    - Correos de confirmación.  
    - Registro en Analytics.  

22. **Preparar lanzamiento**
    22.1. Definir mensaje de lanzamiento y primeras publicaciones en redes sociales.  
    22.2. Preparar un email de anuncio a contactos iniciales (si ya existen).  

Con estas actividades completas antes del **16 de marzo de 2026**, el sitio debería estar **técnicamente listo y funcional** para vender café online en Argentina y Colombia.

