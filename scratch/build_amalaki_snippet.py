import re

sections_order = [
    'ama-header.liquid',
    'ama-hero.liquid',
    'ama-credentials.liquid',
    'ama-benefits.liquid',
    'ama-ingredients.liquid',
    'ama-pricing.liquid',
    'ama-cod-steps.liquid',
    'ama-order-form.liquid',
    'ama-reviews.liquid',
    'ama-faq.liquid',
    'ama-sticky-bar.liquid'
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
<div class="ama-order-modal-overlay" id="amaOrderModalOverlay" onclick="closeAmalakiModalOnBg(event)">
  <div class="ama-modal-container">
    <button type="button" class="ama-modal-close-btn" onclick="closeAmalakiModal()" aria-label="Cerrar">&times;</button>
    <div class="ama-modal-header">
      <span class="ama-section-badge">DESPACHO PRIORITARIO</span>
      <h3>Completa tu Pedido Contraentrega</h3>
      <p>Envío 100% Gratis a Colombia · Pagas en Efectivo en Casa</p>
    </div>

    <!-- Selección de Paquete en Modal -->
    <div class="ama-modal-packages" id="amaModalPackages">
      <label class="ama-modal-pkg-item" onclick="selectAmalakiModalPkg('46348453642414', 74900, '1 Frasco (500g)', this)">
        <div style="display: flex; align-items: center;">
          <input type="radio" name="ama_modal_pack" value="46348453642414">
          <div class="ama-modal-pkg-info">
            <strong>1 Frasco (500g) · 30 días</strong>
            <span>Envío Gratis a Colombia</span>
          </div>
        </div>
        <div class="ama-modal-pkg-price">$74.900</div>
      </label>

      <label class="ama-modal-pkg-item active" onclick="selectAmalakiModalPkg('46348451905710', 124900, 'Paquete x 2 (Más Vendido)', this)">
        <div style="display: flex; align-items: center;">
          <input type="radio" name="ama_modal_pack" value="46348451905710" checked>
          <div class="ama-modal-pkg-info">
            <strong>2 Frascos (1.000g) · MÁS POPULAR</strong>
            <span>Tratamiento 60 días · Ahorras $65.100</span>
          </div>
        </div>
        <div class="ama-modal-pkg-price">$124.900</div>
      </label>

      <label class="ama-modal-pkg-item" onclick="selectAmalakiModalPkg('46348451938478', 164900, 'Paquete x 3 (Mayor Ahorro)', this)">
        <div style="display: flex; align-items: center;">
          <input type="radio" name="ama_modal_pack" value="46348451938478">
          <div class="ama-modal-pkg-info">
            <strong>3 Frascos (1.500g) · MÁXIMO AHORRO</strong>
            <span>Tratamiento 90 días · Ahorras $120.100</span>
          </div>
        </div>
        <div class="ama-modal-pkg-price">$164.900</div>
      </label>
    </div>

    <!-- Campos de Envío -->
    <form id="amaModalOrderForm" onsubmit="submitAmalakiModalOrder(event)">
      <div class="ama-form-group">
        <label for="amaModalNombre">Nombre Completo *</label>
        <input type="text" id="amaModalNombre" required placeholder="Ej: Marcela Gómez Restrepo">
      </div>

      <div class="ama-form-row">
        <div class="ama-form-group">
          <label for="amaModalCelular">Celular / WhatsApp *</label>
          <input type="tel" id="amaModalCelular" required placeholder="Ej: 310 123 4567">
        </div>
        <div class="ama-form-group">
          <label for="amaModalDepto">Departamento *</label>
          <select id="amaModalDepto" required onchange="updateAmalakiModalCities()">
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
            <option value="Norte de Santander">Norte de Santander</option>
            <option value="Quindío">Quindío</option>
            <option value="Cesar">Cesar</option>
            <option value="Córdoba">Córdoba</option>
            <option value="Cauca">Cauca</option>
            <option value="Nariño">Nariño</option>
            <option value="Magdalena">Magdalena</option>
            <option value="Sucre">Sucre</option>
          </select>
        </div>
      </div>

      <div class="ama-form-group">
        <label for="amaModalCiudad">Ciudad / Municipio *</label>
        <input type="text" id="amaModalCiudad" required placeholder="Ej: Medellín">
      </div>

      <div class="ama-form-group">
        <label for="amaModalDireccion">Dirección Completa de Entrega *</label>
        <input type="text" id="amaModalDireccion" required placeholder="Ej: Carrera 43A # 1-50 Apto 402">
      </div>

      <div class="ama-form-group">
        <label for="amaModalNotas">Barrio o Referencia (Opcional)</label>
        <input type="text" id="amaModalNotas" placeholder="Ej: Torre 2, dejar con celador">
      </div>

      <!-- Resumen en Modal -->
      <div class="ama-order-summary">
        <div class="ama-sum-row">
          <span>Paquete:</span>
          <strong id="amaModalSumTitle">Paquete x 2 (Más Vendido)</strong>
        </div>
        <div class="ama-sum-row">
          <span>Envío:</span>
          <strong class="ama-free-shipping">¡100% GRATIS!</strong>
        </div>
        <div class="ama-sum-row total">
          <span>Total en Efectivo:</span>
          <strong id="amaModalSumTotal">$124.900 COP</strong>
        </div>
      </div>

      <button type="submit" class="ama-form-submit-btn">
        <span>FINALIZAR PEDIDO CONTRAENTREGA</span>
      </button>

      <p class="ama-form-security-note">
        📦 Despacho asegurado · Pagas al repartidor cuando llegue a tu casa
      </p>
    </form>
  </div>
</div>

<!-- JAVASCRIPT INTERACTIVO Y GESTIÓN DE PEDIDOS -->
<script>
  var amaActivePackId = '46348451905710';
  var amaActivePrice = 124900;
  var amaActivePackName = 'Paquete x 2 (Más Vendido)';

  function openAmalakiModal(variantId, price, packName) {
    if (variantId) {
      amaActivePackId = variantId;
      amaActivePrice = price;
      amaActivePackName = packName;
      syncAmalakiPackUI();
    }
    var modal = document.getElementById('amaOrderModalOverlay');
    if (modal) {
      modal.classList.add('open');
      document.body.style.overflow = 'hidden';
    }
  }

  function closeAmalakiModal() {
    var modal = document.getElementById('amaOrderModalOverlay');
    if (modal) {
      modal.classList.remove('open');
      document.body.style.overflow = '';
    }
  }

  function closeAmalakiModalOnBg(e) {
    if (e.target && e.target.id === 'amaOrderModalOverlay') {
      closeAmalakiModal();
    }
  }

  function selectAmalakiModalPkg(variantId, price, packName, el) {
    amaActivePackId = variantId;
    amaActivePrice = price;
    amaActivePackName = packName;
    syncAmalakiPackUI();
  }

  function selectAmalakiInlinePkg(variantId, price, packName, el) {
    amaActivePackId = variantId;
    amaActivePrice = price;
    amaActivePackName = packName;
    syncAmalakiPackUI();
  }

  function syncAmalakiPackUI() {
    var formattedPrice = '$' + Number(amaActivePrice).toLocaleString('es-CO') + ' COP';

    // Modal
    var modalItems = document.querySelectorAll('#amaModalPackages .ama-modal-pkg-item');
    modalItems.forEach(function(item) {
      var radio = item.querySelector('input');
      if (radio && radio.value === String(amaActivePackId)) {
        item.classList.add('active');
        radio.checked = true;
      } else {
        item.classList.remove('active');
      }
    });

    var modalSumTitle = document.getElementById('amaModalSumTitle');
    var modalSumTotal = document.getElementById('amaModalSumTotal');
    if (modalSumTitle) modalSumTitle.textContent = amaActivePackName;
    if (modalSumTotal) modalSumTotal.textContent = formattedPrice;

    // Inline Form
    var inlineItems = document.querySelectorAll('#amaInlinePackages .ama-modal-pkg-item');
    inlineItems.forEach(function(item) {
      var radio = item.querySelector('input');
      if (radio && radio.value === String(amaActivePackId)) {
        item.classList.add('active');
        radio.checked = true;
      } else {
        item.classList.remove('active');
      }
    });

    var inlineSumTitle = document.getElementById('amaInlineSumTitle');
    var inlineSumTotal = document.getElementById('amaInlineSumTotal');
    if (inlineSumTitle) inlineSumTitle.textContent = amaActivePackName;
    if (inlineSumTotal) inlineSumTotal.textContent = formattedPrice;

    // Sticky Bar
    var stickyPrice = document.getElementById('amaStickyPrice');
    if (stickyPrice) stickyPrice.textContent = formattedPrice;
  }

  function submitAmalakiInlineOrder(e) {
    e.preventDefault();
    var nombre = document.getElementById('amaInlineNombre').value.trim();
    var tel = document.getElementById('amaInlineTelefono').value.trim();
    var depto = document.getElementById('amaInlineDepto').value;
    var ciudad = document.getElementById('amaInlineCiudad').value.trim();
    var dir = document.getElementById('amaInlineDireccion').value.trim();
    var notas = document.getElementById('amaInlineNotas') ? document.getElementById('amaInlineNotas').value.trim() : '';

    sendAmalakiOrder({
      nombre: nombre,
      tel: tel,
      depto: depto,
      ciudad: ciudad,
      dir: dir,
      notas: notas,
      pack: amaActivePackName,
      price: amaActivePrice,
      variantId: amaActivePackId
    });
  }

  function submitAmalakiModalOrder(e) {
    e.preventDefault();
    var nombre = document.getElementById('amaModalNombre').value.trim();
    var tel = document.getElementById('amaModalCelular').value.trim();
    var depto = document.getElementById('amaModalDepto').value;
    var ciudad = document.getElementById('amaModalCiudad').value.trim();
    var dir = document.getElementById('amaModalDireccion').value.trim();
    var notas = document.getElementById('amaModalNotas') ? document.getElementById('amaModalNotas').value.trim() : '';

    sendAmalakiOrder({
      nombre: nombre,
      tel: tel,
      depto: depto,
      ciudad: ciudad,
      dir: dir,
      notas: notas,
      pack: amaActivePackName,
      price: amaActivePrice,
      variantId: amaActivePackId
    });
  }

  function sendAmalakiOrder(data) {
    var msg = "🌿 *¡HOLA WORLD TV! Deseo realizar mi pedido Contraentrega de AMALAKI:*\n\n" +
              "📦 *Paquete:* " + data.pack + " ($" + Number(data.price).toLocaleString('es-CO') + " COP)\n" +
              "👤 *Nombre:* " + data.nombre + "\n" +
              "📱 *WhatsApp:* " + data.tel + "\n" +
              "📍 *Dirección:* " + data.dir + "\n" +
              "🏙️ *Ciudad / Depto:* " + data.ciudad + ", " + data.depto + "\n";
    if (data.notas) {
      msg += "💬 *Notas de entrega:* " + data.notas + "\n";
    }
    msg += "\n🚚 *Envío Prioritario 100% Gratis · Pago al Recibir en Efectivo.*";

    var waUrl = "https://wa.me/573138760086?text=" + encodeURIComponent(msg);
    window.open(waUrl, "_blank");
  }

  function updateAmalakiInlineCities() {}
  function updateAmalakiModalCities() {}

  document.addEventListener('DOMContentLoaded', function() {
    syncAmalakiPackUI();
  });
</script>
'''

full_snippet = "\n\n".join(compiled_body) + "\n\n" + modal_and_js

with open("shopify-theme/snippets/landing-amalaki.liquid", "w", encoding="utf-8") as f:
    f.write(full_snippet.strip() + "\n")

print(f"Created shopify-theme/snippets/landing-amalaki.liquid successfully ({len(full_snippet)} bytes)!")
