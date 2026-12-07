# World TV Colombia — Tienda Shopify & Landing Pages

Repositorio del tema de Shopify para **[worldtv.com.co](https://www.worldtv.com.co)** (`worldtvcolombia.myshopify.com`), incluyendo la tienda principal, colecciones, carrito lateral con pago contraentrega/en línea y las 9 landing pages de conversión para campañas.

---

## Temas en Shopify

| Tema | ID | Estado | Carpeta espejo |
| :--- | :--- | :--- | :--- |
| **World TV 2026** | `#189125656750` | En vivo (`[live]`) | [`shopify-theme/`](./shopify-theme) |
| **Rebirth WorldTV** | `#190493687982` | Borrador (`[unpublished]`) | [`rebirth-theme/`](./rebirth-theme) |

> [!IMPORTANT]
> La raíz del proyecto contiene los archivos base de trabajo. Antes de hacer `shopify theme push`, se sincronizan los cambios hacia `shopify-theme/` (producción) o `rebirth-theme/` (borrador de rediseño).

---

## Estructura del Repositorio

```text
World-TV-Page/
├── assets/                 # Imágenes, logos (worldtv-logo-25.png, ventury.webp), CSS y JS del tema
├── config/                 # settings_schema.json y settings_data.json
├── layout/                 # theme.liquid (enrutador de vistas, landings y estilos globales)
├── locales/                # Traducciones del tema
├── sections/               # Secciones modulares de la tienda y las 9 landings (*-replica.liquid)
├── snippets/               # Componentes reutilizables (carrito, insignias de pago, topbar, etc.)
├── templates/              # Plantillas JSON (index.json, collection.*.json, page.*.json, 404.json)
├── shopify-theme/          # Espejo listo para despliegue del tema en vivo (#189125656750)
├── rebirth-theme/          # Espejo aislado del rediseño sin publicar (#190493687982)
└── *.html / *.css / *.js   # Archivos estáticos base de referencia local
```

---

## Tienda Principal (Secciones Clave)

- [`sections/header.liquid`](./sections/header.liquid) & [`sections/footer.liquid`](./sections/footer.liquid): Encabezado con buscador, menú de categorías y pie de página con el logo oficial `worldtv-logo-25.png` (*25 Años de Trayectoria*).
- [`sections/hero-banner.liquid`](./sections/hero-banner.liquid): Carrusel principal del homepage.
- [`sections/relax-vision.liquid`](./sections/relax-vision.liquid): Selector interactivo de los 5 modelos de gafas (**Premium**, **Clásicas**, **Chromax**, **Sky**, **Venturi**).
- [`sections/featured-collection.liquid`](./sections/featured-collection.liquid): Vitrina de *Lo Más Vendido*.
- [`sections/kits-combos.liquid`](./sections/kits-combos.liquid): Paquetes y combos promocionales.
- [`sections/outlet-banner.liquid`](./sections/outlet-banner.liquid) & [`sections/testimonials.liquid`](./sections/testimonials.liquid): Banner de Outlet y reseñas de clientes.
- [`snippets/cart-and-checkout.liquid`](./snippets/cart-and-checkout.liquid): Carrito lateral (*drawer*) con cálculo de subtotal, ahorro y checkout dual.

---

## Landing Pages de Producto (9 Activas)

Cada landing funciona de forma autónoma con su sección `*-replica.liquid` y plantilla `page.*.json`, enlazadas desde [`layout/theme.liquid`](./layout/theme.liquid):

| Producto | Ruta en la web | Sección Liquid |
| :--- | :--- | :--- |
| **Colasteel (Cloruro de Magnesio)** | `/cloruro-de-magnesio` | [`sections/landing-colasteel-replica.liquid`](./sections/landing-colasteel-replica.liquid) |
| **Melena de León SI100** | `/melena-de-leon` | [`sections/landing-melena-replica.liquid`](./sections/landing-melena-replica.liquid) |
| **Resveratrol Líquido** | `/resveratrol` | [`sections/landing-resveratrol-replica.liquid`](./sections/landing-resveratrol-replica.liquid) |
| **Cannabix Crema Tópica** | `/cannabix` | [`sections/landing-cannabix-replica.liquid`](./sections/landing-cannabix-replica.liquid) |
| **Amalaki Gamaky** | `/amalaki` | [`sections/landing-amalaki-replica.liquid`](./sections/landing-amalaki-replica.liquid) |
| **Citrato de Magnesio** | `/citrato-de-magnesio` | [`sections/landing-citrato-replica.liquid`](./sections/landing-citrato-replica.liquid) |
| **Colágeno Marino** | `/colageno-marino` | [`sections/landing-colageno-replica.liquid`](./sections/landing-colageno-replica.liquid) |
| **Inositol en Polvo** | `/inositol` | [`sections/landing-inositol-replica.liquid`](./sections/landing-inositol-replica.liquid) |
| **Sérum Facial Vitamina C** | `/serum` | [`sections/landing-serum-replica.liquid`](./sections/landing-serum-replica.liquid) |

### Snippets Compartidos de Landings

- [`snippets/landing-topbar-items.liquid`](./snippets/landing-topbar-items.liquid): Marquesina superior con iconos SVG vectoriales (*+50.000 envíos*, *Envío incluido*, *Addi / Sistecrédito hasta 6 cuotas*, *Registro INVIMA*, *Pago al recibir*).
- [`snippets/landing-payment-badges.liquid`](./snippets/landing-payment-badges.liquid): Tira oficial de medios de pago (Bold, Visa, Mastercard, Amex, PSE, Bancolombia, Nequi, Daviplata, Addi, Sistecrédito, Bre-B y Contraentrega).
- [`snippets/landing-cert-seals.liquid`](./snippets/landing-cert-seals.liquid): Sellos vectoriales de respaldo y confianza.

---

## Despliegue con Shopify CLI

### Requisitos
- [Shopify CLI](https://shopify.dev/docs/api/shopify-cli) autenticado contra la tienda `worldtvcolombia.myshopify.com`.

### Comandos frecuentes

Listar temas disponibles:
```bash
shopify theme list --path shopify-theme
```

Subir cambios específicos al tema **en vivo** (`World TV 2026`):
```bash
shopify theme push --path shopify-theme --theme 189125656750 --allow-live --only sections/relax-vision.liquid
```

Subir cambios al tema **borrador** (`Rebirth WorldTV`):
```bash
shopify theme push --path rebirth-theme --theme 190493687982 --only templates/index.json
```

---

## Notas Técnicas

1. **Límite de tamaño de Shopify (256 KB):** Las secciones en `sections/` no deben superar los `262,144` bytes. Por esta razón los bloques repetitivos (insignias de pago, iconos del topbar, sellos) se mantienen modularizados en `snippets/`.
2. **Estilos aislados:** Las landings cargan `landing-colasteel.css` y pueden no incluir todas las utilidades de Tailwind; cualquier componente compartido en `snippets/` usa CSS encapsulado propio (`<style>`) para garantizar consistencia visual.

