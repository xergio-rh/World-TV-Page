import re

sections_order = [
    'ino-header.liquid',
    'ino-hero.liquid',
    'ino-credentials.liquid',
    'ino-benefits.liquid',
    'ino-ingredients.liquid',
    'ino-pricing.liquid',
    'ino-cod-steps.liquid',
    'ino-order-form.liquid',
    'ino-reviews.liquid',
    'ino-faq.liquid',
    'ino-sticky-bar.liquid'
]

compiled_body = []
for sec_file in sections_order:
    path = f'shopify-theme/sections/{sec_file}'
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    # Strip {% schema %} block
    content_clean = re.sub(r'\{%\s*schema\s*%\}.*?\{%\s*endschema\s*%\}', '', content, flags=re.DOTALL)
    compiled_body.append(content_clean.strip())

modal_and_js = '''
<!-- MODAL DE PEDIDO RÁPIDO (1 CLIC CONTRAENTREGA) -->
<div class="ino-order-modal-overlay" id="inoOrderModalOverlay" onclick="closeInositolModalOnBg(event)">
  <div class="ino-modal-container">
    <button type="button" class="ino-modal-close-btn" onclick="closeInositolModal()" aria-label="Cerrar">&times;</button>
    <div class="ino-modal-header">
      <span class="ino-section-badge">DESPACHO PRIORITARIO</span>
      <h3>Completa tu Pedido Contraentrega</h3>
      <p>Envío 100% Gratis a Colombia · Pagas en Efectivo en Casa</p>
    </div>

    <!-- Selección de Paquete en Modal -->
    <div class="ino-modal-packages" id="inoModalPackages">
      <label class="ino-modal-pkg-item active" onclick="selectInositolModalPkg('47972060758190', 94900, '1 Frasco (450g)', this)">
        <div style="display: flex; align-items: center;">
          <input type="radio" name="ino_modal_pack" value="47972060758190" checked>
          <div class="ino-modal-pkg-info">
            <strong>1 Frasco (450g) · 30 días</strong>
            <span>Envío Gratis a Colombia</span>
          </div>
        </div>
        <div class="ino-modal-pkg-price">$94.900</div>
      </label>

      <label class="ino-modal-pkg-item" onclick="selectInositolModalPkg('47972060790958', 164900, 'Paquete x 2 (Más Vendido)', this)">
        <div style="display: flex; align-items: center;">
          <input type="radio" name="ino_modal_pack" value="47972060790958">
          <div class="ino-modal-pkg-info">
            <strong>2 Frascos (900g) · MÁS POPULAR</strong>
            <span>Tratamiento 60 días · Ahorras $71.100</span>
          </div>
        </div>
        <div class="ino-modal-pkg-price">$164.900</div>
      </label>

      <label class="ino-modal-pkg-item" onclick="selectInositolModalPkg('47972060823726', 214900, 'Paquete x 3 (Mayor Ahorro)', this)">
        <div style="display: flex; align-items: center;">
          <input type="radio" name="ino_modal_pack" value="47972060823726">
          <div class="ino-modal-pkg-info">
            <strong>3 Frascos (1.350g) · MÁXIMO AHORRO</strong>
            <span>Tratamiento 90 días · Ahorras $139.100</span>
          </div>
        </div>
        <div class="ino-modal-pkg-price">$214.900</div>
      </label>
    </div>

    <!-- Campos de Envío -->
    <form id="inoModalOrderForm" onsubmit="submitInositolOrder(event)">
      <div class="ino-form-group">
        <label for="inoModalNombre">Nombre Completo *</label>
        <input type="text" id="inoModalNombre" required placeholder="Ej: Carolina Morales">
      </div>

      <div class="ino-form-row-2">
        <div class="ino-form-group">
          <label for="inoModalCelular">Celular / WhatsApp *</label>
          <input type="tel" id="inoModalCelular" required placeholder="Ej: 310 123 4567">
        </div>
        <div class="ino-form-group">
          <label for="inoModalDepto">Departamento *</label>
          <select id="inoModalDepto" required onchange="updateInositolCities(this.value, 'inoModalCiudad')">
            <option value="">Seleccionar...</option>
            <option value="Antioquia">Antioquia</option>
            <option value="Bogotá D.C.">Bogotá D.C.</option>
            <option value="Valle del Cauca">Valle del Cauca</option>
            <option value="Cundinamarca">Cundinamarca</option>
            <option value="Atlántico">Atlántico</option>
            <option value="Santander">Santander</option>
            <option value="Bolívar">Bolívar</option>
            <option value="Caldas">Caldas</option>
            <option value="Risaralda">Risaralda</option>
            <option value="Tolima">Tolima</option>
            <option value="Huila">Huila</option>
            <option value="Boyacá">Boyacá</option>
            <option value="Meta">Meta</option>
            <option value="Nariño">Nariño</option>
            <option value="Norte de Santander">Norte de Santander</option>
            <option value="Quindío">Quindío</option>
            <option value="Cesar">Cesar</option>
            <option value="Córdoba">Córdoba</option>
            <option value="Magdalena">Magdalena</option>
            <option value="Cauca">Cauca</option>
            <option value="Sucre">Sucre</option>
          </select>
        </div>
      </div>

      <div class="ino-form-row-2">
        <div class="ino-form-group">
          <label for="inoModalCiudad">Ciudad / Municipio *</label>
          <input type="text" id="inoModalCiudad" required placeholder="Ej: Medellín / Bogotá">
        </div>
        <div class="ino-form-group">
          <label for="inoModalBarrio">Barrio</label>
          <input type="text" id="inoModalBarrio" placeholder="Ej: El Poblado / Chapinero">
        </div>
      </div>

      <div class="ino-form-group">
        <label for="inoModalDireccion">Dirección Completa de Entrega *</label>
        <input type="text" id="inoModalDireccion" required placeholder="Ej: Carrera 43A # 1-50 Apto 402">
      </div>

      <button type="submit" class="ino-form-submit-btn" id="inoConfirmBtn">
        <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3"><rect x="1" y="3" width="15" height="13"></rect><polygon points="16 8 20 8 23 11 23 16 16 16 8"></polygon><circle cx="5.5" cy="18.5" r="2.5"></circle><circle cx="18.5" cy="18.5" r="2.5"></circle></svg>
        <span>CONFIRMAR PEDIDO CONTRAENTREGA · $94.900 COP</span>
      </button>

      <button type="button" onclick="sendInositolToWhatsApp()" style="width: 100%; background: #25D366; color: #FFFFFF; font-weight: 800; font-size: 13.5px; padding: 11px; border-radius: 9px; border: none; cursor: pointer; display: flex; align-items: center; justify-content: center; gap: 8px; margin-top: 8px;">
        <svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor"><path d="M.057 24l1.687-6.163c-1.041-1.804-1.588-3.849-1.587-5.946.003-6.556 5.338-11.891 11.893-11.891 3.181.001 6.167 1.24 8.413 3.488 2.245 2.248 3.481 5.236 3.48 8.414-.003 6.557-5.338 11.892-11.893 11.892-1.99-.001-3.951-.5-5.688-1.448l-6.305 1.654zm6.597-3.807c1.676.995 3.276 1.591 5.392 1.592 5.448 0 9.886-4.434 9.889-9.885.002-5.462-4.415-9.89-9.881-9.892-5.452 0-9.887 4.434-9.889 9.884-.001 2.225.651 3.891 1.746 5.634l-.999 3.648 3.742-.981zm11.387-5.464c-.074-.124-.272-.198-.57-.347-.297-.149-1.758-.868-2.031-.967-.272-.099-.47-.149-.669.149-.198.297-.768.967-.941 1.165-.173.198-.347.223-.644.074-.297-.149-1.255-.462-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.297-.347.446-.521.151-.172.2-.296.3-.495.099-.198.05-.372-.025-.521-.075-.148-.669-1.611-.916-2.206-.242-.579-.487-.501-.669-.51l-.57-.01c-.198 0-.52.074-.792.372s-1.04 1.016-1.04 2.479 1.065 2.876 1.213 3.074c.149.198 2.095 3.2 5.076 4.487.709.306 1.263.489 1.694.626.712.226 1.36.194 1.872.118.571-.085 1.758-.719 2.006-1.413.248-.695.248-1.29.173-1.414z"/></svg>
        <span>Pedir por WhatsApp Directo</span>
      </button>

      <p style="text-align: center; font-size: 11px; color: var(--ino-lavender-dim); margin-top: 10px;">
        🔒 Tus datos están protegidos. No cobramos nada por adelantado.
      </p>
    </form>
  </div>
</div>

<script>
  var inoActiveVariant = '47972060758190';
  var inoActivePrice = 94900;
  var inoActivePackName = '1 Frasco (450g)';

  function openInositolModal(variantId, price, packName) {
    if (variantId) inoActiveVariant = variantId;
    if (price) inoActivePrice = price;
    if (packName) inoActivePackName = packName;

    var radios = document.querySelectorAll('input[name="ino_modal_pack"]');
    radios.forEach(function(r) {
      if (r.value === inoActiveVariant) {
        r.checked = true;
        if (r.closest('.ino-modal-pkg-item')) r.closest('.ino-modal-pkg-item').classList.add('active');
      } else {
        r.checked = false;
        if (r.closest('.ino-modal-pkg-item')) r.closest('.ino-modal-pkg-item').classList.remove('active');
      }
    });

    var confirmBtn = document.getElementById('inoConfirmBtn');
    if (confirmBtn) {
      confirmBtn.innerHTML = '<span>CONFIRMAR PEDIDO CONTRAENTREGA · $' + Number(inoActivePrice).toLocaleString('es-CO') + ' COP</span>';
    }

    var overlay = document.getElementById('inoOrderModalOverlay');
    if (overlay) overlay.classList.add('active');
    document.body.style.overflow = 'hidden';
  }

  function closeInositolModal() {
    var overlay = document.getElementById('inoOrderModalOverlay');
    if (overlay) overlay.classList.remove('active');
    document.body.style.overflow = '';
  }

  function closeInositolModalOnBg(e) {
    if (e.target && e.target.id === 'inoOrderModalOverlay') {
      closeInositolModal();
    }
  }

  function selectInositolModalPkg(variantId, price, packName, labelEl) {
    inoActiveVariant = variantId;
    inoActivePrice = price;
    inoActivePackName = packName;

    document.querySelectorAll('.ino-modal-pkg-item').forEach(function(item) {
      item.classList.remove('active');
    });
    if (labelEl) labelEl.classList.add('active');

    var confirmBtn = document.getElementById('inoConfirmBtn');
    if (confirmBtn) {
      confirmBtn.innerHTML = '<span>CONFIRMAR PEDIDO CONTRAENTREGA · $' + Number(price).toLocaleString('es-CO') + ' COP</span>';
    }

    var stickyPrice = document.getElementById('inoStickyPriceText');
    if (stickyPrice) {
      stickyPrice.textContent = '$' + Number(price).toLocaleString('es-CO') + ' COP';
    }
  }

  function selectInositolInlinePkg(variantId, price, packName, labelEl) {
    inoActiveVariant = variantId;
    inoActivePrice = price;
    inoActivePackName = packName;

    var items = document.querySelectorAll('#inoInlinePackages .ino-modal-pkg-item');
    items.forEach(function(item) { item.classList.remove('active'); });
    if (labelEl) labelEl.classList.add('active');

    var confirmBtn = document.getElementById('inoInlineConfirmBtn');
    if (confirmBtn) {
      confirmBtn.innerHTML = '<span>CONFIRMAR PEDIDO CONTRAENTREGA · $' + Number(price).toLocaleString('es-CO') + ' COP</span>';
    }

    var stickyPrice = document.getElementById('inoStickyPriceText');
    if (stickyPrice) {
      stickyPrice.textContent = '$' + Number(price).toLocaleString('es-CO') + ' COP';
    }
  }

  function updateInositolCities(depto, targetSelectId) {
    var select = document.getElementById(targetSelectId);
    if (!select) return;
    select.placeholder = "Ciudad / Municipio (" + depto + ")";
  }

  function submitInositolOrder(e) {
    e.preventDefault();
    var nombre = document.getElementById('inoModalNombre').value.trim();
    var celular = document.getElementById('inoModalCelular').value.trim();
    var depto = document.getElementById('inoModalDepto').value;
    var ciudad = document.getElementById('inoModalCiudad').value.trim();
    var direccion = document.getElementById('inoModalDireccion').value.trim();
    var barrio = document.getElementById('inoModalBarrio').value.trim();

    if (!nombre || !celular || !depto || !ciudad || !direccion) {
      alert('Por favor completa todos los campos obligatorios (*)');
      return;
    }

    var orderData = {
      producto: 'Inositol en Polvo (Orebitol) con Biotina y B12',
      paquete: inoActivePackName,
      precio: inoActivePrice,
      variantId: inoActiveVariant,
      cliente: { nombre: nombre, celular: celular, departamento: depto, ciudad: ciudad, direccion: direccion, barrio: barrio },
      fecha: new Date().toISOString()
    };
    try {
      localStorage.setItem('wtv_last_inositol_order', JSON.stringify(orderData));
    } catch(err) {}

    // Conexión oficial a Shopify Checkout con datos de envío pre-cargados
    var checkoutUrl = '/cart/' + encodeURIComponent(inoActiveVariant) + ':1?note=' + encodeURIComponent('Pedido Contraentrega - Inositol: ' + inoActivePackName + ' | Cliente: ' + nombre + ' - Tel: ' + celular + ' - Dir: ' + direccion + (barrio ? ' (' + barrio + ')' : '') + ', ' + ciudad + ', ' + depto);
    
    if (celular) checkoutUrl += '&checkout[shipping_address][phone]=' + encodeURIComponent(celular);
    if (nombre) checkoutUrl += '&checkout[shipping_address][first_name]=' + encodeURIComponent(nombre);
    if (direccion) checkoutUrl += '&checkout[shipping_address][address1]=' + encodeURIComponent(direccion);
    if (ciudad) checkoutUrl += '&checkout[shipping_address][city]=' + encodeURIComponent(ciudad);
    if (depto) checkoutUrl += '&checkout[shipping_address][province]=' + encodeURIComponent(depto);

    window.location.href = checkoutUrl;
  }

  function submitInositolInlineOrder(e) {
    e.preventDefault();
    var nombre = document.getElementById('inoInlineNombre').value.trim();
    var celular = document.getElementById('inoInlineCelular').value.trim();
    var depto = document.getElementById('inoInlineDepto').value;
    var ciudad = document.getElementById('inoInlineCiudad').value.trim();
    var direccion = document.getElementById('inoInlineDireccion').value.trim();
    var barrio = document.getElementById('inoInlineBarrio').value.trim();

    if (!nombre || !celular || !depto || !ciudad || !direccion) {
      alert('Por favor completa todos los campos obligatorios (*)');
      return;
    }

    var checkoutUrl = '/cart/' + encodeURIComponent(inoActiveVariant) + ':1?note=' + encodeURIComponent('Pedido Contraentrega - Inositol: ' + inoActivePackName + ' | Cliente: ' + nombre + ' - Tel: ' + celular + ' - Dir: ' + direccion + (barrio ? ' (' + barrio + ')' : '') + ', ' + ciudad + ', ' + depto);
    
    if (celular) checkoutUrl += '&checkout[shipping_address][phone]=' + encodeURIComponent(celular);
    if (nombre) checkoutUrl += '&checkout[shipping_address][first_name]=' + encodeURIComponent(nombre);
    if (direccion) checkoutUrl += '&checkout[shipping_address][address1]=' + encodeURIComponent(direccion);
    if (ciudad) checkoutUrl += '&checkout[shipping_address][city]=' + encodeURIComponent(ciudad);
    if (depto) checkoutUrl += '&checkout[shipping_address][province]=' + encodeURIComponent(depto);

    window.location.href = checkoutUrl;
  }

  function sendInositolToWhatsApp() {
    var nombre = (document.getElementById('inoModalNombre') && document.getElementById('inoModalNombre').value.trim()) ||
                 (document.getElementById('inoInlineNombre') && document.getElementById('inoInlineNombre').value.trim()) || 'Cliente';
    var ciudad = (document.getElementById('inoModalCiudad') && document.getElementById('inoModalCiudad').value.trim()) ||
                 (document.getElementById('inoInlineCiudad') && document.getElementById('inoInlineCiudad').value.trim()) || 'Colombia';

    var msg = "¡Hola World TV! 👋 Quiero confirmar mi pedido contraentrega de *Inositol en Polvo (Orebitol)*:\\n\\n" +
              "📦 *Paquete:* " + inoActivePackName + " ($" + Number(inoActivePrice).toLocaleString('es-CO') + " COP)\\n" +
              "👤 *Nombre:* " + nombre + "\\n" +
              "📍 *Ciudad:* " + ciudad + "\\n\\n" +
              "🚚 *Pago:* En efectivo al recibir en casa con Envío 100% Gratis.";

    window.open("https://wa.me/573170662156?text=" + encodeURIComponent(msg), '_blank');
  }

  function toggleInositolFaq(el) {
    if (el) el.classList.toggle('active');
  }
</script>
'''

full_snippet = '\n\n'.join(compiled_body) + '\n\n' + modal_and_js

with open('shopify-theme/snippets/landing-inositol.liquid', 'w', encoding='utf-8') as f:
    f.write(full_snippet.strip() + '\n')

with open('snippets/landing-inositol.liquid', 'w', encoding='utf-8') as f:
    f.write(full_snippet.strip() + '\n')

print('landing-inositol.liquid snippet generated successfully!')

