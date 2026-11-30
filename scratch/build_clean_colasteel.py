import os

# Complete, self-contained, immaculate HTML/Liquid for Colasteel
# Matching Blue Line styling 1:1, but 100% tailored to World TV Colasteel

def build_template(is_liquid=False):
    # Image helper
    def img_tag(filename, alt, extra_style=""):
        if is_liquid:
            return f'<img src="{{{{ "{filename}" | asset_url }}}}" alt="{alt}" style="{extra_style}">'
        else:
            return f'<img src="shopify-theme/assets/{filename}" alt="{alt}" style="{extra_style}">'

    logo_img = img_tag("logo-trimmed.png", "World TV Colombia", "height: 38px; width: auto; max-width: 170px; object-fit: contain; display: block;")
    bottle_hero = img_tag("cloruro_x_1_IA_4a08858f-a74e-4d46-a666-cbb3b61e67df-removebg-preview.png", "Colasteel Cloruro de Magnesio", "max-height: 420px; width: auto; max-width: 100%; object-fit: contain; margin: 0 auto; display: block;")
    
    # Ingredient images
    img_cloruro = img_tag("cloruro.png", "Cloruro de Magnesio", "width: 72px; height: 72px; object-fit: contain; margin: 0 auto;")
    img_colageno = img_tag("colageno.png", "Colágeno Hidrolizado", "width: 72px; height: 72px; object-fit: contain; margin: 0 auto;")
    img_complejob = img_tag("complejoB.png", "Complejo B", "width: 72px; height: 72px; object-fit: contain; margin: 0 auto;")
    img_extracto = img_tag("extractodete.png", "Extracto de Té Verde", "width: 72px; height: 72px; object-fit: contain; margin: 0 auto;")
    img_uva = img_tag("uba.png", "Sabor a Uva Natural", "width: 72px; height: 72px; object-fit: contain; margin: 0 auto;")

    # Combo images
    img_pkg1 = img_tag("cloruro_x_1_IA_4a08858f-a74e-4d46-a666-cbb3b61e67df-removebg-preview.png", "1 Frasco Colasteel", "max-height: 140px; width: auto; object-fit: contain; margin: 0 auto;")
    img_pkg2 = img_tag("cloruroX2.png", "2 Frascos Colasteel", "max-height: 140px; width: auto; object-fit: contain; margin: 0 auto;")
    img_pkg3 = img_tag("cloruroX3.png", "3 Frascos Colasteel", "max-height: 140px; width: auto; object-fit: contain; margin: 0 auto;")

    template = """
<div id="colasteelLanding" class="cs-wrap">
  <!-- 0. HEADER STICKY -->
  <header class="cs-header">
    <div class="cs-header-inner">
      <div class="cs-header-logo">
        __LOGO_IMG__
      </div>
      <div class="cs-header-trust">
        <span>🛡️ Registro INVIMA RSA-0012879-2021</span>
        <span>🚚 Envío Gratis · Pago Contra Entrega</span>
      </div>
      <button type="button" onclick="openOrderModal(2)" class="cs-btn-nav">
        PEDIR AHORA
      </button>
    </div>
  </header>

  <!-- 1. HERO SECTION -->
  <section class="cs-hero">
    <div class="cs-container cs-hero-grid">
      <!-- Columna Imagen -->
      <div class="cs-hero-img-col">
        <div class="cs-hero-bottle-card">
          <span class="cs-badge-top">FÓRMULA LÍQUIDA · 500 ML</span>
          <div class="cs-hero-bottle-wrap">
            __BOTTLE_HERO__
          </div>
          <div class="cs-hero-bottle-footer">
            <span>✓ Calidad Certificada INVIMA</span>
            <span>✓ Sabor Natural a Uva</span>
          </div>
        </div>
      </div>

      <!-- Columna Texto y Oferta -->
      <div class="cs-hero-content">
        <div class="cs-rating-strip">
          <span class="cs-stars">★★★★★</span>
          <strong>4.9 / 5</strong>
          <span>· Más de 12.450 colombianos satisfechos</span>
        </div>

        <h1 class="cs-hero-title">
          Vuelve a moverte con libertad: la fórmula líquida con <span class="cs-cyan">Cloruro de Magnesio puro</span>, Colágeno y Complejo B
        </h1>

        <p class="cs-hero-sub">
          Diseñado para nutrir cartílagos, lubricar articulaciones y calmar calambres y rigidez. Rápida absorción celular sin pastillas gigantes ni pesadez estomacal.
        </p>

        <!-- 4 Badges de Confianza -->
        <div class="cs-trust-pills">
          <div class="cs-pill"><span>⚡ Absorción celular en 5 min</span></div>
          <div class="cs-pill"><span>🍇 Delicioso sabor a uva</span></div>
          <div class="cs-pill"><span>🛡️ Reg. INVIMA RSA-0012879-2021</span></div>
          <div class="cs-pill"><span>🌿 Sin azúcar añadida</span></div>
        </div>

        <!-- Caja de Precio y CTA -->
        <div class="cs-hero-price-box">
          <div class="cs-price-row">
            <div>
              <span class="cs-price-tag">OFERTA DE LANZAMIENTO</span>
              <div class="cs-price-old">$127.500 COP</div>
              <div class="cs-price-current">$101.031 COP</div>
            </div>
            <div class="cs-save-badge">
              <span>AHORRAS</span>
              <strong>21%</strong>
            </div>
          </div>
          <button type="button" onclick="openOrderModal(1)" class="cs-btn-buy">
            🛒 PEDIR AHORA · PAGO CONTRA ENTREGA
          </button>
          <div class="cs-hero-guarantee">
            <span>🚚 Envío Gratis a Colombia</span>
            <span>💵 Pagas al recibir en tu puerta</span>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- 2. POR QUÉ SOMOS TU MEJOR OPCIÓN (FRANJA HIELO) -->
  <section class="cs-franja-ice">
    <div class="cs-container">
      <div class="cs-sec-header">
        <span class="cs-eyebrow">MÁXIMA ABSORCIÓN</span>
        <h2 class="cs-sec-title">¿Por qué somos tu <span class="cs-text-grad">mejor opción</span>?</h2>
        <p class="cs-sec-lead">Colasteel es líquido iónico: tu organismo lo asimila de inmediato sin maltratar tu estómago.</p>
      </div>

      <div class="cs-opt-grid">
        <!-- Tarjeta Mala 1 -->
        <div class="cs-opt-card bad">
          <div class="cs-opt-icon">💊</div>
          <h3>Cápsulas y Pastillas</h3>
          <p>Tardan hasta 4 horas en degradarse. El ácido estomacal destruye hasta el 70% de los nutrientes antes de ser absorbidos.</p>
        </div>

        <!-- Tarjeta Buena (Destacada) -->
        <div class="cs-opt-card featured">
          <span class="cs-card-badge">★ MÁXIMA BIODISPONIBILIDAD</span>
          <div class="cs-opt-icon">💧</div>
          <h3>Colasteel Líquido</h3>
          <p>Absorción celular inmediata del 98%. Los nutrientes llegan de forma directa a cartílagos y músculos sin generar acidez.</p>
        </div>

        <!-- Tarjeta Mala 2 -->
        <div class="cs-opt-card bad">
          <div class="cs-opt-icon">🥣</div>
          <h3>Polvos Genéricos</h3>
          <p>Suelen apelmazarse, tienen sabor arenoso o residual químico y resultan incómodos de preparar y tomar en el día a día.</p>
        </div>
      </div>
    </div>
  </section>

  <!-- 3. DOLOR VS SOLUCIÓN: ¿TE PASA ESTO? (FRANJA HIELO) -->
  <section class="cs-franja-ice" style="padding-top: 0;">
    <div class="cs-container">
      <div class="cs-sec-header">
        <span class="cs-eyebrow">BENEFICIOS REALES</span>
        <h2 class="cs-sec-title">¿Te pasa esto en tus articulaciones?</h2>
        <p class="cs-sec-lead">Descubre la diferencia que experimentas al darle a tu cuerpo los nutrientes correctos.</p>
      </div>

      <div class="cs-compare-grid">
        <!-- Sin Colasteel -->
        <div class="cs-cmp-box bad">
          <div class="cs-cmp-header">
            <span class="cs-cmp-badge bad">✕ SIN COLASTEEL</span>
            <h3>Vivir con Molestias</h3>
          </div>
          <ul class="cs-cmp-list">
            <li><span>✕</span> Rodillas rígidas y crujidos al levantarte por la mañana.</li>
            <li><span>✕</span> Dolor punzante al subir escaleras o agacharte.</li>
            <li><span>✕</span> Calambres musculares nocturnos que interrumpen tu sueño.</li>
            <li><span>✕</span> Dejar de caminar o jugar con tus hijos/nietos por temor al dolor.</li>
            <li><span>✕</span> Depender de analgésicos que te irritan la mucosa gástrica.</li>
          </ul>
        </div>

        <!-- Con Colasteel -->
        <div class="cs-cmp-box good">
          <div class="cs-cmp-header">
            <span class="cs-cmp-badge good">✓ CON COLASTEEL LÍQUIDO</span>
            <h3>Libertad de Movimiento</h3>
          </div>
          <ul class="cs-cmp-list">
            <li><span>✓</span> Te levantas ágil, sin rigidez ni pesadez en las piernas.</li>
            <li><span>✓</span> Cartílagos lubricados y amortiguación natural en cada paso.</li>
            <li><span>✓</span> Músculos relajados, descansados y libres de calambres.</li>
            <li><span>✓</span> Retomas tus caminatas, paseos y actividades favoritas con confianza.</li>
            <li><span>✓</span> Toma diaria rica y refrescante, 100% amigable con tu digestión.</li>
          </ul>
        </div>
      </div>
    </div>
  </section>

  <!-- 4. TRANSFORMACIÓN Y ESTILO DE VIDA -->
  <section class="cs-franja-white">
    <div class="cs-container cs-lifestyle-grid">
      <div class="cs-lifestyle-visual">
        <div class="cs-lifestyle-card">
          <div class="cs-lifestyle-circle">
            <span style="font-size: 42px;">🏃‍♂️</span>
          </div>
          <h3>Salud Articular Integral</h3>
          <p>Tu cuerpo fue diseñado para moverse sin dolor en cada etapa de la vida.</p>
        </div>
      </div>

      <div class="cs-lifestyle-text">
        <span class="cs-eyebrow">TRANSFORMACIÓN DIARIA</span>
        <h2 class="cs-sec-title" style="text-align: left;">Vuelve a disfrutar cada paso que das</h2>
        <p class="cs-sec-lead" style="text-align: left;">
          Caminar por el parque, subir al transporte, viajar o simplemente levantarte de la cama no debería ser una batalla contra el dolor. Con solo 1 cucharada diaria de Colasteel le devuelves a tus articulaciones la nutrición que el tiempo y el desgaste van quitando.
        </p>
        <button type="button" onclick="openOrderModal(2)" class="cs-btn-cta-green">
          QUIERO COLASTEEL AHORA
        </button>
      </div>
    </div>
  </section>

  <!-- 5. INGREDIENTES OFICIALES (5 ACTIVOS EN CADA CUCHARADA) -->
  <section class="cs-franja-noche">
    <div class="cs-container">
      <div class="cs-sec-header">
        <span class="cs-eyebrow">FÓRMULA CIENTÍFICA</span>
        <h2 class="cs-sec-title light">Lo que hay en <span class="cs-text-grad">cada cucharada</span></h2>
        <p class="cs-sec-lead light">Una composición exacta de 5 nutrientes clave seleccionados para regenerar y lubricar.</p>
      </div>

      <div class="cs-ing-grid">
        <!-- 1. Cloruro de Magnesio -->
        <div class="cs-ing-card">
          <div class="cs-ing-icon-box">
            __IMG_CLORURO__
          </div>
          <h4>Cloruro de Magnesio</h4>
          <p>Fija el calcio directamente en los huesos, relaja la musculatura tensa y ayuda a disolver calcificaciones dolorosas.</p>
        </div>

        <!-- 2. Colágeno Hidrolizado -->
        <div class="cs-ing-card">
          <div class="cs-ing-icon-box">
            __IMG_COLAGENO__
          </div>
          <h4>Colágeno Hidrolizado</h4>
          <p>Aporta los aminoácidos indispensables para reconstruir el cartílago articular desgastado y devolver firmeza a los tendones.</p>
        </div>

        <!-- 3. Complejo B -->
        <div class="cs-ing-card">
          <div class="cs-ing-icon-box">
            __IMG_COMPLEJOB__
          </div>
          <h4>Complejo B (B1, B2, B6, B12)</h4>
          <p>Nutre el sistema neuromuscular, alivia la sensación de hormigueo o fatiga y apoya la recuperación de nervios inflamados.</p>
        </div>

        <!-- 4. Extracto de Té -->
        <div class="cs-ing-card">
          <div class="cs-ing-icon-box">
            __IMG_EXTRACTO__
          </div>
          <h4>Extracto de Té Verde</h4>
          <p>Rico en polifenoles antioxidantes que frenan el daño oxidativo y la inflamación crónica en los tejidos conectivos.</p>
        </div>

        <!-- 5. Sabor Natural a Uva -->
        <div class="cs-ing-card">
          <div class="cs-ing-icon-box">
            __IMG_UVA__
          </div>
          <h4>Delicioso Sabor a Uva</h4>
          <p>Fórmula líquida deliciosa y fácil de tomar. Sin azúcar añadida y sin el mal sabor característico de los minerales comunes.</p>
        </div>
      </div>
    </div>
  </section>

  <!-- 6. CÓMO SE TOMA (3 PASOS) -->
  <section class="cs-franja-ice">
    <div class="cs-container">
      <div class="cs-sec-header">
        <span class="cs-eyebrow">RUTINA FÁCIL</span>
        <h2 class="cs-sec-title">Cómo se toma Colasteel</h2>
        <p class="cs-sec-lead">Incorporarlo en tu rutina diaria toma menos de 30 segundos cada mañana.</p>
      </div>

      <div class="cs-steps-grid">
        <div class="cs-step-card">
          <div class="cs-step-number">1</div>
          <h3>Paso 1: Agita</h3>
          <p>Agita suavemente el frasco antes de abrirlo para homogeneizar todos los nutrientes líquidos.</p>
        </div>

        <div class="cs-step-card">
          <div class="cs-step-number">2</div>
          <h3>Paso 2: Sirve</h3>
          <p>Toma una cucharada dosificadora (15 ml) en la mañana. Puedes tomarlo solo o disolverlo en medio vaso de agua.</p>
        </div>

        <div class="cs-step-card">
          <div class="cs-step-number">3</div>
          <h3>Paso 3: Siente el Alivio</h3>
          <p>Sé constante todos los días. La absorción líquida iónica actúa progresivamente fortaleciendo tus articulaciones.</p>
        </div>
      </div>
    </div>
  </section>

  <!-- 7. EVOLUCIÓN DE RESULTADOS -->
  <section class="cs-franja-noche">
    <div class="cs-container">
      <div class="cs-sec-header">
        <span class="cs-eyebrow">RESULTADOS PROGRESIVOS</span>
        <h2 class="cs-sec-title light">Así evoluciona tu experiencia con <span class="cs-text-grad">Colasteel</span></h2>
        <p class="cs-sec-lead light">Los beneficios comprobados que reportan nuestros clientes semana tras semana.</p>
      </div>

      <div class="cs-timeline-grid">
        <div class="cs-timeline-card">
          <span class="cs-tl-badge">DÍAS 1 AL 7</span>
          <h3>Absorción Celular Inmediata</h3>
          <p>El cuerpo asimila el magnesio líquido. Disminuyen los calambres nocturnos, mejora la digestión y sientes mayor ligereza en las extremidades.</p>
        </div>

        <div class="cs-timeline-card">
          <span class="cs-tl-badge">SEMANAS 2 A 4</span>
          <h3>Menos Crujidos y Mayor Alivio</h3>
          <p>El colágeno y el complejo B comienzan a nutrir los cartílagos. Se reduce la rigidez al levantarse y sientes mayor fluidez al caminar o agacharte.</p>
        </div>

        <div class="cs-timeline-card">
          <span class="cs-tl-badge">A PARTIR DEL MES 2</span>
          <h3>Regeneración y Flexibilidad Total</h3>
          <p>Articulaciones protegidas, lubricadas y con movilidad restaurada. Vuelves a realizar tus actividades cotidianas sin miedo al dolor.</p>
        </div>
      </div>
    </div>
  </section>

  <!-- 8. PAQUETES Y COMBOS (OFERTA CLAVE) -->
  <section id="paquetes" class="cs-franja-ice">
    <div class="cs-container">
      <div class="cs-sec-header">
        <span class="cs-eyebrow">PROMOCIÓN POR COMBO</span>
        <h2 class="cs-sec-title">Mientras más llevas, <span class="cs-text-grad">menos pagas</span> por frasco</h2>
        <p class="cs-sec-lead">Todos los paquetes incluyen Envío Gratis a Colombia y Pago Contra Entrega en efectivo.</p>
      </div>

      <div class="cs-pricing-grid">
        <!-- 1 Frasco -->
        <div class="cs-price-card">
          <span class="cs-pkg-tag default">TRATAMIENTO BÁSICO</span>
          <h3>1 Frasco Colasteel</h3>
          <p class="cs-pkg-sub">500 ml · Tratamiento para 20 días</p>
          <div class="cs-pkg-img">
            __IMG_PKG1__
          </div>
          <div class="cs-pkg-price-wrap">
            <div class="cs-pkg-old">$127.500 COP</div>
            <div class="cs-pkg-now">$101.031 COP</div>
            <div class="cs-pkg-free">Envío Gratis Incluido</div>
          </div>
          <button type="button" onclick="openOrderModal(1)" class="cs-btn-pkg default">
            PEDIR 1 FRASCO
          </button>
        </div>

        <!-- 2 Frascos (Recomendado) -->
        <div class="cs-price-card featured">
          <span class="cs-pkg-tag highlight">MÁS VENDIDO · 40 DÍAS</span>
          <h3>Paquete x 2 Frascos</h3>
          <p class="cs-pkg-sub">Tratamiento para 40 días ($89.900 c/u)</p>
          <div class="cs-pkg-img">
            __IMG_PKG2__
          </div>
          <div class="cs-pkg-price-wrap">
            <div class="cs-pkg-old">$202.062 COP</div>
            <div class="cs-pkg-now featured">$179.800 COP</div>
            <div class="cs-pkg-savings">¡Ahorras $22.262 COP + Envío Gratis!</div>
          </div>
          <button type="button" onclick="openOrderModal(2)" class="cs-btn-pkg featured">
            QUIERO EL PAQUETE X 2
          </button>
        </div>

        <!-- 3 Frascos (Ahorro Máximo) -->
        <div class="cs-price-card">
          <span class="cs-pkg-tag best">MÁXIMO AHORRO · 60 DÍAS</span>
          <h3>Paquete x 3 Frascos</h3>
          <p class="cs-pkg-sub">Tratamiento para 60 días ($73.750 c/u)</p>
          <div class="cs-pkg-img">
            __IMG_PKG3__
          </div>
          <div class="cs-pkg-price-wrap">
            <div class="cs-pkg-old">$303.093 COP</div>
            <div class="cs-pkg-now">$221.250 COP</div>
            <div class="cs-pkg-savings">¡Ahorras $81.843 COP + Envío Gratis!</div>
          </div>
          <button type="button" onclick="openOrderModal(3)" class="cs-btn-pkg default">
            PEDIR EL PAQUETE X 3
          </button>
        </div>
      </div>
    </div>
  </section>

  <!-- 9. TESTIMONIOS REALES -->
  <section class="cs-franja-noche">
    <div class="cs-container">
      <div class="cs-sec-header">
        <span class="cs-eyebrow">OPINIONES VERIFICADAS</span>
        <h2 class="cs-sec-title light">Lo que dicen nuestros clientes en Colombia</h2>
        <p class="cs-sec-lead light">Personas reales que recuperaron su movilidad y tranquilidad con Colasteel.</p>
      </div>

      <div class="cs-reviews-grid">
        <div class="cs-review-card">
          <div class="cs-rev-stars">★★★★★</div>
          <p class="cs-rev-text">"Tenía un dolor constante en la rodilla derecha al bajar las gradas. Con el segundo frasco de Colasteel ya camino sin molestias y no cruje como antes. Excelente producto."</p>
          <div class="cs-rev-author">
            <strong>Carlos Sierra</strong>
            <span>Medellín · Compra verificada</span>
          </div>
        </div>

        <div class="cs-review-card">
          <div class="cs-rev-stars">★★★★★</div>
          <p class="cs-rev-text">"El sabor a uva es delicioso, nada que ver con esas pastillas duras que me caían pésimo al estómago. Me ha servido muchísimo para la espalda y las manos."</p>
          <div class="cs-rev-author">
            <strong>Martha Lucía Gómez</strong>
            <span>Bogotá D.C. · Compra verificada</span>
          </div>
        </div>

        <div class="cs-review-card">
          <div class="cs-rev-stars">★★★★★</div>
          <p class="cs-rev-text">"Tomo Colasteel todas las mañanas con mi desayuno. Me quitó la rigidez de las piernas y ya duermo sin esos calambres molestos en las pantorrillas."</p>
          <div class="cs-rev-author">
            <strong>Jesús Alberto Sánchez</strong>
            <span>Cali · Compra verificada</span>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- 10. TABLA COMPARATIVA -->
  <section class="cs-franja-ice">
    <div class="cs-container">
      <div class="cs-sec-header">
        <span class="cs-eyebrow">LA DIFERENCIA CLAVE</span>
        <h2 class="cs-sec-title">¿Por qué Colasteel frente a otras opciones?</h2>
        <p class="cs-sec-lead">Mira la comparativa directa entre nuestra fórmula líquida y las presentaciones tradicionales.</p>
      </div>

      <div class="cs-table-wrap">
        <table class="cs-table">
          <thead>
            <tr>
              <th>Característica</th>
              <th class="cs-col-feat">Colasteel Líquido</th>
              <th>Cápsulas Comunes</th>
              <th>Polvos Genéricos</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>Velocidad de Absorción</strong></td>
              <td class="cs-col-feat"><span class="cs-check">✓</span> Menos de 5 min (98%)</td>
              <td><span class="cs-cross">✕</span> 2 a 4 horas (lenta)</td>
              <td><span class="cs-cross">✕</span> Digestión pesada</td>
            </tr>
            <tr>
              <td><strong>Tolerancia Gástrica</strong></td>
              <td class="cs-col-feat"><span class="cs-check">✓</span> Cero acidez ni pesadez</td>
              <td><span class="cs-cross">✕</span> Puede irritar el estómago</td>
              <td><span class="cs-cross">✕</span> Causa gases e hinchazón</td>
            </tr>
            <tr>
              <td><strong>Fórmula Combinada</strong></td>
              <td class="cs-col-feat"><span class="cs-check">✓</span> Cloruro + Colágeno + B + Té</td>
              <td><span class="cs-cross">✕</span> Solo 1 mineral aislado</td>
              <td><span class="cs-cross">✕</span> Frecuentemente sin magnesio</td>
            </tr>
            <tr>
              <td><strong>Sabor y Facilidad</strong></td>
              <td class="cs-col-feat"><span class="cs-check">✓</span> Delicioso sabor a uva</td>
              <td><span class="cs-cross">✕</span> Pastillas difíciles de tragar</td>
              <td><span class="cs-cross">✕</span> Sabor arenoso a químicos</td>
            </tr>
            <tr>
              <td><strong>Envío y Pago</strong></td>
              <td class="cs-col-feat"><span class="cs-check">✓</span> Envío Gratis + Pago al recibir</td>
              <td><span class="cs-cross">✕</span> Exigen tarjeta previa</td>
              <td><span class="cs-cross">✕</span> Fletes adicionales</td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>
  </section>

  <!-- 11. GARANTÍA Y ENVÍO -->
  <section class="cs-franja-white">
    <div class="cs-container">
      <div class="cs-guarantee-grid">
        <div class="cs-gt-card">
          <div class="cs-gt-icon">🚚</div>
          <h3>Envío Gratis Nacional</h3>
          <p>Despacho en 24 a 48 horas a cualquier ciudad o municipio de Colombia con Servientrega, Coordinadora o Envía.</p>
        </div>
        <div class="cs-gt-card">
          <div class="cs-gt-icon">💵</div>
          <h3>Pago Contra Entrega</h3>
          <p>Cero riesgo para ti. Pagas en efectivo al repartidor únicamente cuando el producto llegue a la puerta de tu casa.</p>
        </div>
        <div class="cs-gt-card">
          <div class="cs-gt-icon">🛡️</div>
          <h3>Garantía y Calidad INVIMA</h3>
          <p>Producto original elaborado bajo rigurosos estándares sanitarios con Registro Oficial RSA-0012879-2021.</p>
        </div>
      </div>
    </div>
  </section>

  <!-- 12. PREGUNTAS FRECUENTES (FAQ) -->
  <section class="cs-franja-ice">
    <div class="cs-container" style="max-width: 800px;">
      <div class="cs-sec-header">
        <span class="cs-eyebrow">DUDAS RESUELTAS</span>
        <h2 class="cs-sec-title">Preguntas Frecuentes</h2>
        <p class="cs-sec-lead">Todo lo que necesitas saber antes de iniciar tu tratamiento.</p>
      </div>

      <div class="cs-faq-list">
        <details class="cs-faq-item">
          <summary>¿Qué es Colasteel y para qué sirve?</summary>
          <p>Colasteel es un suplemento dietario líquido que combina Cloruro de Magnesio de alta pureza con Colágeno Hidrolizado, Complejo B y Extracto de Té. Ayuda a nutrir cartílagos, relajar músculos tensos y devolver la flexibilidad articular.</p>
        </details>

        <details class="cs-faq-item">
          <summary>¿Cómo y a qué hora se debe tomar?</summary>
          <p>Se recomienda tomar una cucharada dosificadora (15 ml) al día, preferiblemente en la mañana antes o después del desayuno. Puedes tomarlo puro o mezclado en medio vaso de agua.</p>
        </details>

        <details class="cs-faq-item">
          <summary>¿Las personas con diabetes o hipertensión lo pueden tomar?</summary>
          <p>Sí. Colasteel es una fórmula funcional sin azúcar añadida. Si tienes alguna condición médica especial o tomas medicación crónica, siempre aconsejamos consultar con tu médico tratante.</p>
        </details>

        <details class="cs-faq-item">
          <summary>¿Cuánto tarda en llegar mi pedido?</summary>
          <p>Los envíos tardan entre 2 a 4 días hábiles dependiendo de tu ciudad o municipio. Te enviamos número de guía por WhatsApp para que rastrees tu paquete.</p>
        </details>

        <details class="cs-faq-item">
          <summary>¿Cómo realizo el pago?</summary>
          <p>Pagas en efectivo al repartidor de la transportadora en el momento exacto en que recibes el paquete en tu casa u oficina.</p>
        </details>
      </div>
    </div>
  </section>

  <!-- 13. CIERRE FINAL -->
  <section class="cs-franja-noche" style="text-align: center; padding: 70px 20px;">
    <div class="cs-container" style="max-width: 700px;">
      <span class="cs-eyebrow">DECIDE HOY POR TU SALUD</span>
      <h2 class="cs-sec-title light" style="font-size: 36px; margin: 20px 0 15px;">
        Tus articulaciones te lo van a agradecer
      </h2>
      <p class="cs-sec-lead light" style="margin-bottom: 30px;">
        Aprovecha la promoción con envío 100% gratis a toda Colombia y pago contra entrega al recibir.
      </p>
      <button type="button" onclick="openOrderModal(2)" class="cs-btn-cta-green" style="font-size: 18px; padding: 18px 36px;">
        PEDIR AHORA · PAGO CONTRA ENTREGA
      </button>
    </div>
  </section>

  <!-- 14. FOOTER LEGAL -->
  <footer class="cs-footer">
    <div class="cs-container">
      <div style="margin-bottom: 20px;">
        __LOGO_IMG__
      </div>
      <p class="cs-footer-disclaimer">
        Colasteel® es un suplemento dietario líquido a base de Cloruro de Magnesio, Colágeno Hidrolizado, Complejo B y Extracto de Té. Registro Sanitario INVIMA No. RSA-0012879-2021. Este producto es un suplemento dietario, no es un medicamento y no suple una alimentación equilibrada.
      </p>
      <div class="cs-footer-meta">
        <span>© 2026 World TV Colombia · Todos los derechos reservados</span>
        <span>Línea Oficial WhatsApp: (+57) 317 066 2156</span>
      </div>
    </div>
  </footer>

  <!-- 15. STICKY BAR INFERIOR -->
  <div class="cs-sticky-bar">
    <div class="cs-sticky-inner">
      <div class="cs-sticky-info">
        <span class="cs-st-note">Envío Gratis a Colombia</span>
        <strong id="stickyBarPrice" class="cs-st-price">$179.800 COP</strong>
      </div>
      <button type="button" onclick="openOrderModal(2)" class="cs-st-btn">
        <span>PEDIR CONTRA ENTREGA</span>
        <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><path d="M5 12h14"/><path d="m12 5 7 7-7 7"/></svg>
      </button>
    </div>
  </div>

  <!-- 16. MODAL RADIX DE COMPRA COD (100% FUNCIONAL) -->
  <div id="csOrderModal" class="cs-modal-overlay hidden">
    <div class="cs-modal-box">
      <div class="cs-modal-header">
        __LOGO_IMG__
        <button type="button" onclick="closeOrderModal()" class="cs-modal-close">&times;</button>
      </div>

      <div class="cs-modal-body">
        <!-- Badge Social Proof -->
        <div class="cs-modal-trust">
          <div class="cs-modal-avatars">⭐ 4.9</div>
          <div>
            <strong>Más de 12.450 clientes satisfechos</strong>
            <span>Envío gratis · Pagas al recibir en tu puerta</span>
          </div>
        </div>

        <!-- Selector de Paquetes -->
        <label class="cs-form-label">Selecciona tu paquete:</label>
        <div class="cs-modal-pkgs">
          <div class="cs-mod-pkg" data-pkg="1" onclick="modalSelectPkg(1)">
            <div class="cs-mod-radio"></div>
            <div class="cs-mod-pkg-info">
              <strong>1 Frasco Colasteel (500 ml)</strong>
              <span>Tratamiento 20 días</span>
            </div>
            <div class="cs-mod-pkg-price">$101.031</div>
          </div>

          <div class="cs-mod-pkg selected" data-pkg="2" onclick="modalSelectPkg(2)">
            <span class="cs-mod-tag">MÁS VENDIDO</span>
            <div class="cs-mod-radio checked"></div>
            <div class="cs-mod-pkg-info">
              <strong>Paquete x 2 Frascos</strong>
              <span>Tratamiento 40 días ($89.900 c/u)</span>
            </div>
            <div class="cs-mod-pkg-price highlight">$179.800</div>
          </div>

          <div class="cs-mod-pkg" data-pkg="3" onclick="modalSelectPkg(3)">
            <span class="cs-mod-tag best">MÁXIMO AHORRO</span>
            <div class="cs-mod-radio"></div>
            <div class="cs-mod-pkg-info">
              <strong>Paquete x 3 Frascos</strong>
              <span>Tratamiento 60 días ($73.750 c/u)</span>
            </div>
            <div class="cs-mod-pkg-price">$221.250</div>
          </div>
        </div>

        <!-- Formulario COD -->
        <form id="csModalForm" onsubmit="handleModalSubmit(event)">
          <div class="cs-form-group">
            <label class="cs-form-label">Nombre y Apellido *</label>
            <input type="text" id="csName" required placeholder="Ej: Marcela Gómez" class="cs-input">
          </div>

          <div class="cs-form-group">
            <label class="cs-form-label">Teléfono WhatsApp *</label>
            <input type="tel" id="csPhone" required placeholder="Ej: 310 123 4567" class="cs-input">
          </div>

          <div class="cs-form-group">
            <label class="cs-form-label">Dirección de Entrega y Barrio *</label>
            <input type="text" id="csAddress" required placeholder="Ej: Cra 15 # 85-20 Apto 402, Barrio El Poblado" class="cs-input">
          </div>

          <div class="cs-form-row">
            <div class="cs-form-group">
              <label class="cs-form-label">Departamento *</label>
              <select id="csDepto" required onchange="handleDeptoChange(this.value)" class="cs-select">
                <option value="">Selecciona...</option>
                <option value="ANT">ANTIOQUIA</option>
                <option value="BOG">BOGOTÁ D.C.</option>
                <option value="VAC">VALLE DEL CAUCA</option>
                <option value="ATL">ATLÁNTICO</option>
                <option value="SAN">SANTANDER</option>
                <option value="CUN">CUNDINAMARCA</option>
                <option value="BOL">BOLÍVAR</option>
                <option value="CAL">CALDAS</option>
                <option value="RIS">RISARALDA</option>
                <option value="QUI">QUINDÍO</option>
                <option value="TOL">TOLIMA</option>
                <option value="HUI">HUILA</option>
                <option value="MET">META</option>
                <option value="COR">CÓRDOBA</option>
                <option value="MAG">MAGDALENA</option>
                <option value="CES">CESAR</option>
                <option value="NAR">NARIÑO</option>
                <option value="CAU">CAUCA</option>
                <option value="BOY">BOYACÁ</option>
                <option value="NSA">NORTE DE SANTANDER</option>
              </select>
            </div>
            <div class="cs-form-group">
              <label class="cs-form-label">Ciudad *</label>
              <select id="csCity" required disabled class="cs-select disabled">
                <option value="">Primero depto</option>
              </select>
            </div>
          </div>

          <div class="cs-notice-box">
            <strong>Pago Contra Entrega:</strong> Pagas en efectivo al repartidor cuando recibas tu pedido en la puerta de tu casa.
          </div>

          <button type="submit" id="csSubmitBtn" class="cs-modal-submit-btn">
            🚚 Confirmar Pedido Contraentrega - $179.800 COP
          </button>
        </form>
      </div>
    </div>
  </div>
</div>

<!-- JAVASCRIPT DE INTERACTIVIDAD -->
<script>
(function() {
  var packages = {
    1: { name: '1 Frasco Colasteel (500 ml)', price: '$101.031 COP' },
    2: { name: 'Paquete x 2 Frascos Colasteel [MÁS VENDIDO]', price: '$179.800 COP' },
    3: { name: 'Paquete x 3 Frascos Colasteel [MÁXIMO AHORRO]', price: '$221.250 COP' }
  };

  var currentPkg = 2;

  window.openOrderModal = function(pkgId) {
    if (window.Shopify && window.Shopify.designMode) {
      console.log('Modal deshabilitado en editor de Shopify para facilitar edición');
      return;
    }
    var modal = document.getElementById('csOrderModal');
    if (modal) {
      modal.classList.remove('hidden');
      document.body.style.overflow = 'hidden';
      if (pkgId) modalSelectPkg(pkgId);
    }
  };

  window.closeOrderModal = function() {
    var modal = document.getElementById('csOrderModal');
    if (modal) {
      modal.classList.add('hidden');
      document.body.style.overflow = '';
    }
  };

  window.modalSelectPkg = function(pkgId) {
    currentPkg = pkgId;
    var pkgData = packages[pkgId] || packages[2];

    document.querySelectorAll('.cs-mod-pkg').forEach(function(el) {
      var p = parseInt(el.getAttribute('data-pkg'));
      var radio = el.querySelector('.cs-mod-radio');
      if (p === pkgId) {
        el.classList.add('selected');
        if (radio) radio.classList.add('checked');
      } else {
        el.classList.remove('selected');
        if (radio) radio.classList.remove('checked');
      }
    });

    var submitBtn = document.getElementById('csSubmitBtn');
    if (submitBtn) {
      submitBtn.innerText = '🚚 Confirmar Pedido Contraentrega - ' + pkgData.price;
    }

    var stPrice = document.getElementById('stickyBarPrice');
    if (stPrice) {
      stPrice.innerText = pkgData.price;
    }
  };

  var ciudadesPorDepto = {
    "ANT": ["Medellín", "Bello", "Itagüí", "Envigado", "Rionegro", "Apartadó", "Sabaneta", "Caldas"],
    "BOG": ["Bogotá D.C."],
    "VAC": ["Cali", "Buenaventura", "Palmira", "Tuluá", "Yumbo", "Cartago", "Buga", "Jamundí"],
    "ATL": ["Barranquilla", "Soledad", "Malambo", "Sabanalarga", "Baranoa", "Puerto Colombia"],
    "SAN": ["Bucaramanga", "Floridablanca", "Girón", "Piedecuesta", "Barrancabermeja", "San Gil"],
    "CUN": ["Soacha", "Chía", "Zipaquirá", "Facatativá", "Mosquera", "Madrid", "Funza", "Fusagasugá", "Girardot"],
    "BOL": ["Cartagena", "Magangué", "Turbaco", "Arjona", "El Carmen de Bolívar"],
    "CAL": ["Manizales", "La Dorada", "Villamaría", "Chinchiná", "Riosucio"],
    "RIS": ["Pereira", "Dosquebradas", "Santa Rosa de Cabal"],
    "QUI": ["Armenia", "Calarcá", "La Tebaida", "Montenegro", "Quimbaya"],
    "TOL": ["Ibagué", "Espinal", "Melgar", "Chaparral", "Líbano"],
    "HUI": ["Neiva", "Pitalito", "Garzón", "La Plata"],
    "MET": ["Villavicencio", "Acacías", "Granada", "Puerto López"],
    "COR": ["Montería", "Lorica", "Cereté", "Sahagún", "Montelíbano"],
    "MAG": ["Santa Marta", "Ciénaga", "Fundación", "El Banco", "Plato"],
    "CES": ["Valledupar", "Aguachica", "Agustín Codazzi", "Bosconia"],
    "NAR": ["Pasto", "Tumaco", "Ipiales", "Túquerres"],
    "CAU": ["Popayán", "Santander de Quilichao", "Puerto Tejada", "Patía"],
    "BOY": ["Tunja", "Duitama", "Sogamoso", "Chiquinquirá", "Paipa"],
    "NSA": ["Cúcuta", "Ocaña", "Villa del Rosario", "Los Patios", "Pamplona"]
  };

  window.handleDeptoChange = function(depto) {
    var citySelect = document.getElementById('csCity');
    if (!citySelect) return;
    citySelect.innerHTML = '';
    if (ciudadesPorDepto[depto]) {
      citySelect.disabled = false;
      citySelect.classList.remove('disabled');
      ciudadesPorDepto[depto].forEach(function(c) {
        var opt = document.createElement('option');
        opt.value = c;
        opt.textContent = c;
        citySelect.appendChild(opt);
      });
    } else {
      citySelect.disabled = true;
      citySelect.classList.add('disabled');
      var defOpt = document.createElement('option');
      defOpt.value = '';
      defOpt.textContent = 'Primero depto';
      citySelect.appendChild(defOpt);
    }
  };

  window.handleModalSubmit = function(e) {
    e.preventDefault();
    var name = document.getElementById('csName').value;
    var phone = document.getElementById('csPhone').value;
    var addr = document.getElementById('csAddress').value;
    var deptoEl = document.getElementById('csDepto');
    var depto = deptoEl.options[deptoEl.selectedIndex].text;
    var city = document.getElementById('csCity').value;
    var pkg = packages[currentPkg];

    if (!name || !phone || !addr || !city) {
      alert('Por favor completa todos los campos requeridos (*)');
      return;
    }

    var text = encodeURIComponent(
      '¡Hola World TV! 🌟 Quiero confirmar mi pedido contraentrega:\\n\\n' +
      '📦 *Producto:* ' + pkg.name + '\\n' +
      '💰 *Total a Pagar:* ' + pkg.price + ' (Envío Gratis)\\n\\n' +
      '👤 *Nombre:* ' + name + '\\n' +
      '📱 *Teléfono:* ' + phone + '\\n' +
      '📍 *Dirección:* ' + addr + '\\n' +
      '🏙️ *Ciudad/Dpto:* ' + city + ', ' + depto + '\\n\\n' +
      '✅ Confirmo que recibiré y pagaré en efectivo al repartidor.'
    );

    window.open('https://wa.me/573170662156?text=' + text, '_blank');
    closeOrderModal();
  };

  // Close modal when clicking outside
  document.addEventListener('click', function(e) {
    var modal = document.getElementById('csOrderModal');
    if (modal && e.target === modal) {
      closeOrderModal();
    }
  });
})();
</script>
"""
    template = template.replace("__LOGO_IMG__", logo_img)
    template = template.replace("__BOTTLE_HERO__", bottle_hero)
    template = template.replace("__IMG_CLORURO__", img_cloruro)
    template = template.replace("__IMG_COLAGENO__", img_colageno)
    template = template.replace("__IMG_COMPLEJOB__", img_complejob)
    template = template.replace("__IMG_EXTRACTO__", img_extracto)
    template = template.replace("__IMG_UVA__", img_uva)
    template = template.replace("__IMG_PKG1__", img_pkg1)
    template = template.replace("__IMG_PKG2__", img_pkg2)
    template = template.replace("__IMG_PKG3__", img_pkg3)
    return template

# Dedicated, self-contained CSS that recreates Blue Line 100% with NO conflicts
clean_css = """
/* ============================================================================
   COLASTEEL REPLICA EXACTA DE BLUE LINE (100% CRO, ZERO LEAKAGE, ZERO CONFLICTS)
   ============================================================================ */

/* Design Tokens */
:root {
  --cs-noche: #071330;
  --cs-noche-card: #0B1D45;
  --cs-navy: #0F172A;
  --cs-ice: #F4F7FB;
  --cs-white: #FFFFFF;
  --cs-brand: #2563EB;
  --cs-cyan: #38BDF8;
  --cs-green: #10B981;
  --cs-green-hover: #059669;
  --cs-muted: #64748B;
  --cs-border: #E2E8F0;
  --cs-border-dark: rgba(255, 255, 255, 0.12);
}

.cs-wrap {
  width: 100%;
  overflow-x: hidden;
  font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
  color: var(--cs-navy);
  line-height: 1.5;
  margin: 0;
  padding: 0;
}

.cs-container {
  max-width: 1180px;
  margin: 0 auto;
  padding: 0 20px;
}

/* 0. HEADER */
.cs-header {
  position: sticky;
  top: 0;
  z-index: 100;
  background-color: var(--cs-noche);
  border-bottom: 1px solid var(--cs-border-dark);
  padding: 10px 0;
}
.cs-header-inner {
  max-width: 1180px;
  margin: 0 auto;
  padding: 0 20px;
  display: flex;
  align-items: center;
  justify-content: space-between;
}
.cs-header-logo img {
  height: 38px !important;
  width: auto !important;
  max-width: 170px !important;
  display: block;
  object-fit: contain;
}
.cs-header-trust {
  display: none;
  align-items: center;
  gap: 18px;
  font-size: 13px;
  font-weight: 600;
  color: #94A3B8;
}
@media (min-width: 768px) {
  .cs-header-trust { display: flex; }
}
.cs-btn-nav {
  background: linear-gradient(135deg, #10B981, #059669);
  color: #FFFFFF;
  font-weight: 800;
  font-size: 13px;
  padding: 8px 18px;
  border-radius: 9999px;
  border: none;
  cursor: pointer;
  box-shadow: 0 4px 12px rgba(16, 185, 129, 0.3);
  transition: transform 0.15s ease;
}
.cs-btn-nav:hover { transform: scale(1.03); }

/* 1. HERO */
.cs-hero {
  background: radial-gradient(120% 90% at 50% 20%, #102E72 0%, #071330 50%, #030816 100%);
  color: #FFFFFF;
  padding: 40px 0 60px;
  position: relative;
  overflow: hidden;
}
.cs-hero-grid {
  display: grid;
  grid-template-columns: 1fr;
  gap: 36px;
  align-items: center;
}
@media (min-width: 860px) {
  .cs-hero-grid {
    grid-template-columns: 440px 1fr;
    gap: 48px;
  }
}
.cs-hero-bottle-card {
  background: rgba(255, 255, 255, 0.04);
  border: 1px solid rgba(255, 255, 255, 0.12);
  border-radius: 28px;
  padding: 30px 20px;
  text-align: center;
  box-shadow: 0 20px 50px rgba(0, 0, 0, 0.4);
  position: relative;
}
.cs-badge-top {
  display: inline-block;
  background: rgba(56, 189, 248, 0.15);
  border: 1px solid rgba(56, 189, 248, 0.4);
  color: var(--cs-cyan);
  font-size: 11px;
  font-weight: 800;
  letter-spacing: 0.8px;
  padding: 5px 14px;
  border-radius: 9999px;
  margin-bottom: 20px;
}
.cs-hero-bottle-wrap img {
  max-height: 400px !important;
  width: auto !important;
  max-width: 100% !important;
  object-fit: contain;
  margin: 0 auto;
  filter: drop-shadow(0 15px 30px rgba(0, 0, 0, 0.6));
}
.cs-hero-bottle-footer {
  display: flex;
  justify-content: center;
  gap: 16px;
  margin-top: 18px;
  font-size: 12px;
  color: #94A3B8;
  font-weight: 600;
}

.cs-rating-strip {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 13px;
  color: #E2E8F0;
  margin-bottom: 14px;
}
.cs-stars { color: #FBBF24; letter-spacing: 2px; }
.cs-hero-title {
  font-size: 32px;
  line-height: 1.18;
  font-weight: 900;
  color: #FFFFFF;
  margin-bottom: 16px;
}
@media (min-width: 768px) {
  .cs-hero-title { font-size: 42px; }
}
.cs-cyan { color: var(--cs-cyan); }
.cs-hero-sub {
  font-size: 16px;
  line-height: 1.55;
  color: #CBD5E1;
  margin-bottom: 24px;
}
.cs-trust-pills {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
  margin-bottom: 28px;
}
.cs-pill {
  background: rgba(255, 255, 255, 0.08);
  border: 1px solid rgba(255, 255, 255, 0.15);
  border-radius: 9999px;
  padding: 6px 14px;
  font-size: 13px;
  font-weight: 600;
  color: #F1F5F9;
}
.cs-hero-price-box {
  background: rgba(11, 29, 69, 0.85);
  border: 1px solid rgba(56, 189, 248, 0.3);
  border-radius: 22px;
  padding: 24px;
  box-shadow: 0 16px 36px rgba(0, 0, 0, 0.4);
}
.cs-price-row {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 16px;
}
.cs-price-tag {
  font-size: 11px;
  font-weight: 800;
  color: #38BDF8;
  letter-spacing: 0.5px;
}
.cs-price-old {
  font-size: 14px;
  text-decoration: line-through;
  color: #94A3B8;
}
.cs-price-current {
  font-size: 32px;
  font-weight: 900;
  color: #FFFFFF;
}
.cs-save-badge {
  background: #10B981;
  color: #FFFFFF;
  padding: 8px 12px;
  border-radius: 14px;
  text-align: center;
}
.cs-save-badge span { display: block; font-size: 10px; font-weight: 700; }
.cs-save-badge strong { display: block; font-size: 18px; font-weight: 900; }

.cs-btn-buy {
  width: 100%;
  background: linear-gradient(135deg, #10B981, #059669);
  color: #FFFFFF;
  font-size: 17px;
  font-weight: 800;
  padding: 16px;
  border-radius: 14px;
  border: none;
  cursor: pointer;
  box-shadow: 0 8px 24px rgba(16, 185, 129, 0.4);
  transition: transform 0.15s, box-shadow 0.15s;
}
.cs-btn-buy:hover {
  transform: translateY(-2px);
  box-shadow: 0 12px 28px rgba(16, 185, 129, 0.5);
}
.cs-hero-guarantee {
  display: flex;
  justify-content: center;
  gap: 20px;
  margin-top: 14px;
  font-size: 12px;
  color: #94A3B8;
  font-weight: 600;
}

/* 2. FRANJAS Y SECCIONES COMUNES */
.cs-franja-ice {
  background-color: var(--cs-ice);
  padding: 68px 0;
}
.cs-franja-white {
  background-color: var(--cs-white);
  padding: 68px 0;
}
.cs-franja-noche {
  background-color: var(--cs-noche);
  color: #FFFFFF;
  padding: 68px 0;
}
.cs-sec-header {
  text-align: center;
  max-width: 720px;
  margin: 0 auto 42px;
}
.cs-eyebrow {
  display: inline-block;
  background: #EFF6FF;
  border: 1px solid #BFDBFE;
  color: #1D4ED8;
  font-size: 11px;
  font-weight: 800;
  letter-spacing: 0.8px;
  padding: 5px 14px;
  border-radius: 9999px;
  margin-bottom: 12px;
}
.cs-franja-noche .cs-eyebrow {
  background: rgba(56, 189, 248, 0.15);
  border-color: rgba(56, 189, 248, 0.35);
  color: var(--cs-cyan);
}
.cs-sec-title {
  font-size: 28px;
  font-weight: 900;
  color: var(--cs-navy);
  line-height: 1.22;
  margin-bottom: 12px;
}
.cs-sec-title.light { color: #FFFFFF; }
@media (min-width: 768px) {
  .cs-sec-title { font-size: 38px; }
}
.cs-text-grad {
  background: linear-gradient(90deg, #2563EB, #0284C7);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
}
.cs-franja-noche .cs-text-grad {
  background: linear-gradient(90deg, #38BDF8, #60A5FA);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
}
.cs-sec-lead {
  font-size: 16px;
  color: var(--cs-muted);
  line-height: 1.55;
}
.cs-sec-lead.light { color: #94A3B8; }

/* 3. CARDS OPCIONES (POR QUÉ SOMOS MEJOR) */
.cs-opt-grid {
  display: grid;
  grid-template-columns: 1fr;
  gap: 24px;
}
@media (min-width: 768px) {
  .cs-opt-grid { grid-template-columns: repeat(3, 1fr); }
}
.cs-opt-card {
  background: #FFFFFF;
  border: 1px solid var(--cs-border);
  border-radius: 20px;
  padding: 30px 24px;
  box-shadow: 0 4px 16px rgba(0, 0, 0, 0.04);
  position: relative;
  transition: transform 0.2s;
}
.cs-opt-card:hover { transform: translateY(-4px); }
.cs-opt-card.featured {
  border: 2px solid var(--cs-brand);
  background: linear-gradient(180deg, #F0F9FF 0%, #FFFFFF 100%);
  box-shadow: 0 12px 30px rgba(37, 99, 235, 0.12);
}
.cs-card-badge {
  position: absolute;
  top: -12px;
  left: 20px;
  background: var(--cs-brand);
  color: #FFFFFF;
  font-size: 10px;
  font-weight: 800;
  padding: 4px 10px;
  border-radius: 9999px;
  letter-spacing: 0.5px;
}
.cs-opt-icon { font-size: 32px; margin-bottom: 16px; }
.cs-opt-card h3 {
  font-size: 19px;
  font-weight: 800;
  color: var(--cs-navy);
  margin-bottom: 10px;
}
.cs-opt-card p {
  font-size: 14px;
  color: var(--cs-muted);
  line-height: 1.5;
}

/* 4. DOLOR VS SOLUCIÓN */
.cs-compare-grid {
  display: grid;
  grid-template-columns: 1fr;
  gap: 24px;
  max-width: 980px;
  margin: 0 auto;
}
@media (min-width: 768px) {
  .cs-compare-grid { grid-template-columns: 1fr 1fr; }
}
.cs-cmp-box {
  background: #FFFFFF;
  border-radius: 22px;
  padding: 30px 26px;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.05);
}
.cs-cmp-box.bad { border: 1px solid #FECACA; background: #FFFBFB; }
.cs-cmp-box.good { border: 2px solid #10B981; background: #F7FEFA; }
.cs-cmp-header { margin-bottom: 20px; }
.cs-cmp-badge {
  display: inline-block;
  font-size: 11px;
  font-weight: 800;
  letter-spacing: 0.6px;
  padding: 4px 10px;
  border-radius: 6px;
  margin-bottom: 8px;
}
.cs-cmp-badge.bad { background: #FEE2E2; color: #DC2626; }
.cs-cmp-badge.good { background: #D1FAE5; color: #059669; }
.cs-cmp-box h3 { font-size: 20px; font-weight: 800; color: var(--cs-navy); }
.cs-cmp-list { list-style: none; padding: 0; margin: 0; }
.cs-cmp-list li {
  display: flex;
  gap: 12px;
  align-items: flex-start;
  font-size: 14px;
  color: #334155;
  margin-bottom: 14px;
  line-height: 1.45;
}
.cs-cmp-list li span { font-weight: 900; }
.cs-cmp-box.bad .cs-cmp-list li span { color: #EF4444; }
.cs-cmp-box.good .cs-cmp-list li span { color: #10B981; }

/* 5. LIFESTYLE */
.cs-lifestyle-grid {
  display: grid;
  grid-template-columns: 1fr;
  gap: 36px;
  align-items: center;
}
@media (min-width: 768px) {
  .cs-lifestyle-grid { grid-template-columns: 1fr 1fr; gap: 50px; }
}
.cs-lifestyle-card {
  background: linear-gradient(135deg, #F0FDF4 0%, #FFFFFF 100%);
  border: 1px solid #BBF7D0;
  border-radius: 28px;
  padding: 40px 30px;
  text-align: center;
  box-shadow: 0 10px 30px rgba(16, 185, 129, 0.08);
}
.cs-lifestyle-circle {
  width: 90px;
  height: 90px;
  background: #DCFCE7;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  margin: 0 auto 20px;
}
.cs-lifestyle-card h3 { font-size: 22px; font-weight: 800; color: #065F46; margin-bottom: 10px; }
.cs-lifestyle-card p { font-size: 15px; color: #047857; line-height: 1.5; }
.cs-btn-cta-green {
  display: inline-block;
  background: linear-gradient(135deg, #10B981, #059669);
  color: #FFFFFF;
  font-size: 16px;
  font-weight: 800;
  padding: 16px 32px;
  border-radius: 14px;
  border: none;
  cursor: pointer;
  box-shadow: 0 8px 24px rgba(16, 185, 129, 0.35);
  margin-top: 24px;
  transition: transform 0.15s;
}
.cs-btn-cta-green:hover { transform: scale(1.02); }

/* 6. INGREDIENTES */
.cs-ing-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 20px;
}
@media (min-width: 990px) {
  .cs-ing-grid { grid-template-columns: repeat(5, 1fr); }
}
.cs-ing-card {
  background: var(--cs-noche-card);
  border: 1px solid rgba(255, 255, 255, 0.1);
  border-radius: 20px;
  padding: 24px 18px;
  text-align: center;
  transition: transform 0.2s, border-color 0.2s;
}
.cs-ing-card:hover {
  transform: translateY(-4px);
  border-color: var(--cs-cyan);
}
.cs-ing-icon-box {
  width: 80px;
  height: 80px;
  margin: 0 auto 16px;
  display: flex;
  align-items: center;
  justify-content: center;
  background: rgba(255, 255, 255, 0.05);
  border-radius: 50%;
  border: 1px solid rgba(255, 255, 255, 0.1);
}
.cs-ing-card h4 {
  font-size: 16px;
  font-weight: 800;
  color: #FFFFFF;
  margin-bottom: 8px;
}
.cs-ing-card p {
  font-size: 13px;
  color: #94A3B8;
  line-height: 1.45;
}

/* 7. PASOS (CÓMO SE TOMA) */
.cs-steps-grid {
  display: grid;
  grid-template-columns: 1fr;
  gap: 24px;
}
@media (min-width: 768px) {
  .cs-steps-grid { grid-template-columns: repeat(3, 1fr); }
}
.cs-step-card {
  background: #FFFFFF;
  border: 1px solid var(--cs-border);
  border-radius: 20px;
  padding: 32px 24px;
  box-shadow: 0 4px 16px rgba(0, 0, 0, 0.04);
  position: relative;
}
.cs-step-number {
  width: 44px;
  height: 44px;
  background: #EFF6FF;
  border: 2px solid #BFDBFE;
  color: var(--cs-brand);
  font-size: 20px;
  font-weight: 900;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  margin-bottom: 18px;
}
.cs-step-card h3 { font-size: 18px; font-weight: 800; color: var(--cs-navy); margin-bottom: 8px; }
.cs-step-card p { font-size: 14px; color: var(--cs-muted); line-height: 1.5; }

/* 8. LÍNEA DE TIEMPO */
.cs-timeline-grid {
  display: grid;
  grid-template-columns: 1fr;
  gap: 24px;
}
@media (min-width: 768px) {
  .cs-timeline-grid { grid-template-columns: repeat(3, 1fr); }
}
.cs-timeline-card {
  background: var(--cs-noche-card);
  border: 1px solid rgba(255, 255, 255, 0.1);
  border-radius: 20px;
  padding: 28px 22px;
}
.cs-tl-badge {
  display: inline-block;
  background: rgba(56, 189, 248, 0.15);
  color: var(--cs-cyan);
  font-size: 11px;
  font-weight: 800;
  padding: 4px 10px;
  border-radius: 6px;
  margin-bottom: 14px;
  letter-spacing: 0.5px;
}
.cs-timeline-card h3 { font-size: 17px; font-weight: 800; color: #FFFFFF; margin-bottom: 10px; }
.cs-timeline-card p { font-size: 14px; color: #94A3B8; line-height: 1.5; }

/* 9. PRICING & COMBOS */
.cs-pricing-grid {
  display: grid;
  grid-template-columns: 1fr;
  gap: 24px;
  align-items: stretch;
}
@media (min-width: 860px) {
  .cs-pricing-grid { grid-template-columns: repeat(3, 1fr); }
}
.cs-price-card {
  background: #FFFFFF;
  border: 1px solid var(--cs-border);
  border-radius: 24px;
  padding: 32px 24px;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.05);
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  position: relative;
  transition: transform 0.2s;
}
.cs-price-card:hover { transform: translateY(-4px); }
.cs-price-card.featured {
  border: 2px solid var(--cs-brand);
  background: linear-gradient(180deg, #F0F9FF 0%, #FFFFFF 100%);
  box-shadow: 0 16px 36px rgba(37, 99, 235, 0.15);
}
.cs-pkg-tag {
  align-self: flex-start;
  font-size: 11px;
  font-weight: 800;
  letter-spacing: 0.5px;
  padding: 4px 12px;
  border-radius: 9999px;
  margin-bottom: 12px;
}
.cs-pkg-tag.default { background: #F1F5F9; color: #475569; }
.cs-pkg-tag.highlight { background: var(--cs-brand); color: #FFFFFF; }
.cs-pkg-tag.best { background: #10B981; color: #FFFFFF; }
.cs-price-card h3 { font-size: 21px; font-weight: 800; color: var(--cs-navy); margin-bottom: 4px; }
.cs-pkg-sub { font-size: 13px; color: var(--cs-muted); margin-bottom: 16px; }
.cs-pkg-img {
  height: 160px;
  display: flex;
  align-items: center;
  justify-content: center;
  margin-bottom: 20px;
}
.cs-pkg-img img {
  max-height: 150px !important;
  width: auto !important;
  object-fit: contain;
}
.cs-pkg-price-wrap { margin-bottom: 20px; }
.cs-pkg-old { font-size: 14px; text-decoration: line-through; color: #94A3B8; }
.cs-pkg-now { font-size: 30px; font-weight: 900; color: var(--cs-navy); }
.cs-pkg-now.featured { color: var(--cs-brand); }
.cs-pkg-free { font-size: 12px; font-weight: 700; color: #10B981; margin-top: 4px; }
.cs-pkg-savings { font-size: 12px; font-weight: 800; color: #10B981; margin-top: 4px; }

.cs-btn-pkg {
  width: 100%;
  padding: 14px;
  font-size: 15px;
  font-weight: 800;
  border-radius: 12px;
  border: none;
  cursor: pointer;
  transition: transform 0.15s, box-shadow 0.15s;
}
.cs-btn-pkg.default {
  background: var(--cs-navy);
  color: #FFFFFF;
}
.cs-btn-pkg.default:hover { background: #1E293B; }
.cs-btn-pkg.featured {
  background: linear-gradient(135deg, #10B981, #059669);
  color: #FFFFFF;
  box-shadow: 0 8px 20px rgba(16, 185, 129, 0.4);
}
.cs-btn-pkg.featured:hover { transform: scale(1.02); }

/* 10. REVIEWS */
.cs-reviews-grid {
  display: grid;
  grid-template-columns: 1fr;
  gap: 24px;
}
@media (min-width: 768px) {
  .cs-reviews-grid { grid-template-columns: repeat(3, 1fr); }
}
.cs-review-card {
  background: var(--cs-noche-card);
  border: 1px solid rgba(255, 255, 255, 0.1);
  border-radius: 20px;
  padding: 28px 22px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
}
.cs-rev-stars { color: #FBBF24; letter-spacing: 2px; font-size: 16px; margin-bottom: 12px; }
.cs-rev-text { font-size: 14px; color: #E2E8F0; line-height: 1.55; margin-bottom: 18px; font-style: italic; }
.cs-rev-author strong { display: block; font-size: 14px; color: #FFFFFF; }
.cs-rev-author span { font-size: 12px; color: #94A3B8; }

/* 11. TABLA COMPARATIVA */
.cs-table-wrap {
  background: #FFFFFF;
  border: 1px solid var(--cs-border);
  border-radius: 22px;
  overflow-x: auto;
  box-shadow: 0 6px 24px rgba(0, 0, 0, 0.05);
}
.cs-table {
  width: 100%;
  border-collapse: collapse;
  min-width: 600px;
}
.cs-table th, .cs-table td {
  padding: 16px 20px;
  text-align: left;
  font-size: 14px;
  border-bottom: 1px solid var(--cs-border);
}
.cs-table th {
  background: #F8FAFC;
  font-weight: 800;
  color: var(--cs-navy);
}
.cs-table td.cs-col-feat {
  background: #F0F9FF;
  font-weight: 700;
  color: #0284C7;
}
.cs-table th.cs-col-feat {
  background: #E0F2FE;
  color: #0369A1;
}
.cs-check { color: #10B981; font-weight: 900; margin-right: 6px; }
.cs-cross { color: #EF4444; font-weight: 900; margin-right: 6px; }

/* 12. GARANTÍA */
.cs-guarantee-grid {
  display: grid;
  grid-template-columns: 1fr;
  gap: 24px;
}
@media (min-width: 768px) {
  .cs-guarantee-grid { grid-template-columns: repeat(3, 1fr); }
}
.cs-gt-card {
  background: #FFFFFF;
  border: 1px solid var(--cs-border);
  border-radius: 20px;
  padding: 30px 24px;
  text-align: center;
  box-shadow: 0 4px 16px rgba(0, 0, 0, 0.04);
}
.cs-gt-icon { font-size: 36px; margin-bottom: 14px; }
.cs-gt-card h3 { font-size: 18px; font-weight: 800; color: var(--cs-navy); margin-bottom: 8px; }
.cs-gt-card p { font-size: 14px; color: var(--cs-muted); line-height: 1.5; }

/* 13. FAQ */
.cs-faq-list {
  display: flex;
  flex-direction: column;
  gap: 12px;
}
.cs-faq-item {
  background: #FFFFFF;
  border: 1px solid var(--cs-border);
  border-radius: 14px;
  padding: 18px 22px;
  cursor: pointer;
  transition: border-color 0.15s;
}
.cs-faq-item:hover { border-color: #CBD5E1; }
.cs-faq-item summary {
  font-size: 15px;
  font-weight: 800;
  color: var(--cs-navy);
  outline: none;
}
.cs-faq-item p {
  font-size: 14px;
  color: var(--cs-muted);
  line-height: 1.55;
  margin-top: 12px;
  padding-top: 12px;
  border-top: 1px solid #F1F5F9;
}

/* 14. FOOTER */
.cs-footer {
  background: #030816;
  border-top: 1px solid rgba(255, 255, 255, 0.1);
  padding: 40px 0 90px;
  text-align: center;
  color: #94A3B8;
  font-size: 12px;
}
.cs-footer img {
  height: 38px !important;
  width: auto !important;
  margin: 0 auto 20px !important;
  object-fit: contain;
  display: block;
}
.cs-footer-disclaimer {
  max-width: 680px;
  margin: 0 auto 20px;
  line-height: 1.6;
}
.cs-footer-meta {
  display: flex;
  flex-wrap: wrap;
  justify-content: center;
  gap: 20px;
}

/* 15. STICKY BAR */
.cs-sticky-bar {
  position: fixed;
  bottom: 0;
  left: 0;
  right: 0;
  z-index: 99;
  background: rgba(7, 19, 48, 0.95);
  backdrop-filter: blur(12px);
  border-top: 1px solid rgba(255, 255, 255, 0.15);
  padding: 10px 16px;
  box-shadow: 0 -8px 24px rgba(0, 0, 0, 0.4);
}
.cs-sticky-inner {
  max-width: 1180px;
  margin: 0 auto;
  display: flex;
  align-items: center;
  justify-content: space-between;
}
.cs-st-note { display: block; font-size: 11px; color: #94A3B8; font-weight: 600; }
.cs-st-price { display: block; font-size: 20px; font-weight: 900; color: #FFFFFF; line-height: 1.1; }
.cs-st-btn {
  background: linear-gradient(135deg, #10B981, #059669);
  color: #FFFFFF;
  font-size: 14px;
  font-weight: 800;
  padding: 12px 20px;
  border-radius: 12px;
  border: none;
  cursor: pointer;
  display: flex;
  align-items: center;
  gap: 8px;
  box-shadow: 0 4px 14px rgba(16, 185, 129, 0.4);
}

/* 16. MODAL COD */
.cs-modal-overlay {
  position: fixed;
  inset: 0;
  z-index: 1000;
  background: rgba(0, 0, 0, 0.85);
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 16px;
  overflow-y: auto;
}
.cs-modal-overlay.hidden { display: none !important; }
.cs-modal-box {
  background: #FFFFFF;
  border-radius: 22px;
  width: 100%;
  max-width: 480px;
  max-height: 90vh;
  display: flex;
  flex-direction: column;
  overflow: hidden;
  box-shadow: 0 25px 60px rgba(0, 0, 0, 0.5);
}
.cs-modal-header {
  height: 56px;
  display: flex;
  align-items: center;
  justify-content: center;
  border-bottom: 1px solid var(--cs-border);
  position: relative;
  padding: 0 16px;
}
.cs-modal-header img {
  height: 32px !important;
  width: auto !important;
  object-fit: contain;
}
.cs-modal-close {
  position: absolute;
  right: 14px;
  top: 10px;
  font-size: 26px;
  background: none;
  border: none;
  color: #94A3B8;
  cursor: pointer;
}
.cs-modal-body {
  padding: 18px;
  overflow-y: auto;
}
.cs-modal-trust {
  background: linear-gradient(135deg, #0B2356, #1E40AF);
  color: #FFFFFF;
  border-radius: 14px;
  padding: 12px 14px;
  display: flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 16px;
}
.cs-modal-avatars {
  background: #FBBF24;
  color: #000;
  font-size: 12px;
  font-weight: 900;
  padding: 4px 8px;
  border-radius: 8px;
}
.cs-modal-trust strong { display: block; font-size: 13px; }
.cs-modal-trust span { display: block; font-size: 11px; opacity: 0.9; }

.cs-form-label {
  display: block;
  font-size: 13px;
  font-weight: 700;
  color: var(--cs-navy);
  margin-bottom: 6px;
}
.cs-modal-pkgs {
  display: flex;
  flex-direction: column;
  gap: 8px;
  margin-bottom: 16px;
}
.cs-mod-pkg {
  border: 1px solid var(--cs-border);
  border-radius: 12px;
  padding: 10px 14px;
  display: flex;
  align-items: center;
  gap: 10px;
  cursor: pointer;
  position: relative;
  transition: all 0.15s;
}
.cs-mod-pkg.selected {
  border: 2px solid var(--cs-brand);
  background: #EFF6FF;
}
.cs-mod-tag {
  position: absolute;
  top: -8px;
  right: 12px;
  background: var(--cs-brand);
  color: #FFFFFF;
  font-size: 9px;
  font-weight: 900;
  padding: 2px 8px;
  border-radius: 9999px;
}
.cs-mod-tag.best { background: #10B981; }
.cs-mod-radio {
  width: 16px;
  height: 16px;
  border-radius: 50%;
  border: 2px solid #CBD5E1;
  display: flex;
  align-items: center;
  justify-content: center;
}
.cs-mod-radio.checked {
  border-color: var(--cs-brand);
  background: var(--cs-brand);
}
.cs-mod-radio.checked:after {
  content: '';
  width: 6px;
  height: 6px;
  border-radius: 50%;
  background: #FFFFFF;
}
.cs-mod-pkg-info { flex: 1; }
.cs-mod-pkg-info strong { display: block; font-size: 13px; color: var(--cs-navy); }
.cs-mod-pkg-info span { display: block; font-size: 11px; color: var(--cs-muted); }
.cs-mod-pkg-price { font-size: 14px; font-weight: 800; color: var(--cs-navy); }
.cs-mod-pkg-price.highlight { color: var(--cs-brand); }

.cs-form-group { margin-bottom: 12px; }
.cs-form-row { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; }
.cs-input, .cs-select {
  width: 100%;
  height: 42px;
  border: 1px solid var(--cs-border);
  border-radius: 10px;
  padding: 0 12px;
  font-size: 14px;
  outline: none;
  background: #FFFFFF;
  color: var(--cs-navy);
  box-sizing: border-box;
}
.cs-input:focus, .cs-select:focus { border-color: var(--cs-brand); }
.cs-select.disabled { background: #F8FAFC; color: #94A3B8; cursor: not-allowed; }
.cs-notice-box {
  background: #ECFDF5;
  border: 1px solid #A7F3D0;
  color: #065F46;
  border-radius: 10px;
  padding: 10px 12px;
  font-size: 12px;
  line-height: 1.4;
  margin-bottom: 14px;
}
.cs-modal-submit-btn {
  width: 100%;
  background: linear-gradient(135deg, #10B981, #059669);
  color: #FFFFFF;
  font-size: 15px;
  font-weight: 900;
  padding: 14px;
  border-radius: 12px;
  border: none;
  cursor: pointer;
  box-shadow: 0 6px 18px rgba(16, 185, 129, 0.4);
}
"""

# 1. Write the clean CSS file
with open("shopify-theme/assets/landing-colasteel.css", "w", encoding="utf-8") as f:
    f.write(clean_css)
with open("assets/landing-colasteel.css", "w", encoding="utf-8") as f:
    f.write(clean_css)
print("Updated landing-colasteel.css")

# 2. Write the Liquid snippet
liquid_header = """{% comment %}
  Colasteel® - Cloruro de Magnesio Líquido con Colágeno
  Diseño idéntico a Blue Line Colombia (100% Mobile & Desktop CRO)
{% endcomment %}

<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@600;700;800;900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{{ 'landing-colasteel.css' | asset_url }}">

"""
liquid_template = liquid_header + build_template(is_liquid=True)

with open("shopify-theme/snippets/landing-colasteel.liquid", "w", encoding="utf-8") as f:
    f.write(liquid_template)
with open("snippets/landing-colasteel.liquid", "w", encoding="utf-8") as f:
    f.write(liquid_template)
print("Updated landing-colasteel.liquid")

# 3. Write local test HTML
local_header = """<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Cloruro de Magnesio Líquido con Colágeno | Colasteel® – World TV Colombia</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@600;700;800;900&display=swap" rel="stylesheet">
  <style>
""" + clean_css + """
  </style>
</head>
<body style="margin: 0; padding: 0;">
"""
local_template = local_header + build_template(is_liquid=False) + "\n</body>\n</html>\n"

with open("cloruro-de-magnesio.html", "w", encoding="utf-8") as f:
    f.write(local_template)
print("Updated local cloruro-de-magnesio.html")

print("ALL TEMPLATES REBUILT CLEANLY!")

