import re

sections_order = [
    'cm-header.liquid',
    'cm-hero.liquid',
    'cm-credentials.liquid',
    'cm-benefits.liquid',
    'cm-ingredients.liquid',
    'cm-pricing.liquid',
    'cm-cod-steps.liquid',
    'cm-order-form.liquid',
    'cm-reviews.liquid',
    'cm-faq.liquid',
    'cm-sticky-bar.liquid'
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
<div class="cm-order-modal-overlay" id="cmOrderModalOverlay" onclick="closeColagenoModalOnBg(event)">
  <div class="cm-modal-container">
    <button type="button" class="cm-modal-close-btn" onclick="closeColagenoModal()" aria-label="Cerrar">&times;</button>
    <div class="cm-modal-header">
      <span class="cm-section-badge">DESPACHO PRIORITARIO</span>
      <h3>Completa tu Pedido Contraentrega</h3>
      <p>Envío 100% Gratis a Colombia · Pagas en Efectivo en Casa</p>
    </div>

    <!-- Selección de Paquete en Modal -->
    <div class="cm-modal-packages" id="cmModalPackages">
      <label class="cm-modal-pkg-item" onclick="selectColagenoModalPkg('47991856267438', 84900, '1 Frasco (500 ml)', this)">
        <div style="display: flex; align-items: center;">
          <input type="radio" name="cm_modal_pack" value="47991856267438">
          <div class="cm-modal-pkg-info">
            <strong>1 Frasco (500 ml) · 30 días</strong>
            <span>Envío Gratis a Colombia</span>
          </div>
        </div>
        <div class="cm-modal-pkg-price">$84.900</div>
      </label>

      <label class="cm-modal-pkg-item active" onclick="selectColagenoModalPkg('47991856300206', 144900, 'Paquete x 2 (Más Vendido)', this)">
        <div style="display: flex; align-items: center;">
          <input type="radio" name="cm_modal_pack" value="47991856300206" checked>
          <div class="cm-modal-pkg-info">
            <strong>2 Frascos (1.000 ml) · MÁS POPULAR</strong>
            <span>Tratamiento 60 días · Ahorras $75.100</span>
          </div>
        </div>
        <div class="cm-modal-pkg-price">$144.900</div>
      </label>

      <label class="cm-modal-pkg-item" onclick="selectColagenoModalPkg('47991856332974', 184900, 'Paquete x 3 (Mayor Ahorro)', this)">
        <div style="display: flex; align-items: center;">
          <input type="radio" name="cm_modal_pack" value="47991856332974">
          <div class="cm-modal-pkg-info">
            <strong>3 Frascos (1.500 ml) · MÁXIMO AHORRO</strong>
            <span>Tratamiento 90 días · Ahorras $145.100</span>
          </div>
        </div>
        <div class="cm-modal-pkg-price">$184.900</div>
      </label>
    </div>

    <!-- Campos de Envío -->
    <form id="cmModalOrderForm" onsubmit="submitColagenoModalOrder(event)">
      <div class="cm-form-group">
        <label for="cmModalNombre">Nombre Completo *</label>
        <input type="text" id="cmModalNombre" required placeholder="Ej: Patricia Elena Morales">
      </div>

      <div class="cm-form-row">
        <div class="cm-form-group">
          <label for="cmModalCelular">Celular / WhatsApp *</label>
          <input type="tel" id="cmModalCelular" required placeholder="Ej: 310 123 4567">
        </div>
        <div class="cm-form-group">
          <label for="cmModalDepto">Departamento *</label>
          <select id="cmModalDepto" required>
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

      <div class="cm-form-group">
        <label for="cmModalCiudad">Ciudad / Municipio *</label>
        <input type="text" id="cmModalCiudad" required placeholder="Ej: Cali">
      </div>

      <div class="cm-form-group">
        <label for="cmModalDireccion">Dirección Completa de Entrega *</label>
        <input type="text" id="cmModalDireccion" required placeholder="Ej: Carrera 15 # 85-30 Apto 501">
      </div>

      <div class="cm-form-group">
        <label for="cmModalNotas">Barrio o Referencia (Opcional)</label>
        <input type="text" id="cmModalNotas" placeholder="Ej: Torre 2, dejar en recepción">
      </div>

      <!-- Resumen en Modal -->
      <div class="cm-order-summary">
        <div class="cm-sum-row">
          <span>Paquete:</span>
          <strong id="cmModalSumTitle">Paquete x 2 (Más Vendido)</strong>
        </div>
        <div class="cm-sum-row">
          <span>Envío:</span>
          <strong class="cm-free-shipping">¡100% GRATIS!</strong>
        </div>
        <div class="cm-sum-row total">
          <span>Total en Efectivo:</span>
          <strong id="cmModalSumTotal">$144.900 COP</strong>
        </div>
      </div>

      <button type="submit" class="cm-form-submit-btn">
        <span>FINALIZAR PEDIDO CONTRAENTREGA</span>
      </button>

      <p class="cm-form-security-note">
        🌊 Despacho asegurado · Pagas en efectivo al mensajero al recibir
      </p>
    </form>
  </div>
</div>

<!-- JAVASCRIPT INTERACTIVO Y GESTIÓN DE PEDIDOS -->
<script>
  var cmActivePackId = '47991856300206';
  var cmActivePrice = 144900;
  var cmActivePackName = 'Paquete x 2 (Más Vendido)';

  function openColagenoModal(variantId, price, packName) {
    if (variantId) {
      cmActivePackId = variantId;
      cmActivePrice = price;
      cmActivePackName = packName;
      syncColagenoPackUI();
    }
    var modal = document.getElementById('cmOrderModalOverlay');
    if (modal) {
      modal.classList.add('open');
      document.body.style.overflow = 'hidden';
    }
  }

  function closeColagenoModal() {
    var modal = document.getElementById('cmOrderModalOverlay');
    if (modal) {
      modal.classList.remove('open');
      document.body.style.overflow = '';
    }
  }

  function closeColagenoModalOnBg(e) {
    if (e.target && e.target.id === 'cmOrderModalOverlay') {
      closeColagenoModal();
    }
  }

  function selectColagenoModalPkg(variantId, price, packName, el) {
    cmActivePackId = variantId;
    cmActivePrice = price;
    cmActivePackName = packName;
    syncColagenoPackUI();
  }

  function selectColagenoInlinePkg(variantId, price, packName, el) {
    cmActivePackId = variantId;
    cmActivePrice = price;
    cmActivePackName = packName;
    syncColagenoPackUI();
  }

  function syncColagenoPackUI() {
    var formattedPrice = '$' + Number(cmActivePrice).toLocaleString('es-CO') + ' COP';

    // Modal
    var modalItems = document.querySelectorAll('#cmModalPackages .cm-modal-pkg-item');
    modalItems.forEach(function(item) {
      var radio = item.querySelector('input');
      if (radio && radio.value === String(cmActivePackId)) {
        item.classList.add('active');
        radio.checked = true;
      } else {
        item.classList.remove('active');
      }
    });

    var modalSumTitle = document.getElementById('cmModalSumTitle');
    var modalSumTotal = document.getElementById('cmModalSumTotal');
    if (modalSumTitle) modalSumTitle.textContent = cmActivePackName;
    if (modalSumTotal) modalSumTotal.textContent = formattedPrice;

    // Inline Form
    var inlineItems = document.querySelectorAll('#cmInlinePackages .cm-modal-pkg-item');
    inlineItems.forEach(function(item) {
      var radio = item.querySelector('input');
      if (radio && radio.value === String(cmActivePackId)) {
        item.classList.add('active');
        radio.checked = true;
      } else {
        item.classList.remove('active');
      }
    });

    var inlineSumTitle = document.getElementById('cmInlineSumTitle');
    var inlineSumTotal = document.getElementById('cmInlineSumTotal');
    if (inlineSumTitle) inlineSumTitle.textContent = cmActivePackName;
    if (inlineSumTotal) inlineSumTotal.textContent = formattedPrice;

    // Sticky Bar
    var stickyPrice = document.getElementById('cmStickyPrice');
    if (stickyPrice) stickyPrice.textContent = formattedPrice;
  }

  function submitColagenoInlineOrder(e) {
    e.preventDefault();
    var nombre = document.getElementById('cmInlineNombre').value.trim();
    var tel = document.getElementById('cmInlineTelefono').value.trim();
    var depto = document.getElementById('cmInlineDepto').value;
    var ciudad = document.getElementById('cmInlineCiudad').value.trim();
    var dir = document.getElementById('cmInlineDireccion').value.trim();
    var notas = document.getElementById('cmInlineNotas') ? document.getElementById('cmInlineNotas').value.trim() : '';

    sendColagenoOrder({
      nombre: nombre,
      tel: tel,
      depto: depto,
      ciudad: ciudad,
      dir: dir,
      notas: notas,
      pack: cmActivePackName,
      price: cmActivePrice,
      variantId: cmActivePackId
    });
  }

  function submitColagenoModalOrder(e) {
    e.preventDefault();
    var nombre = document.getElementById('cmModalNombre').value.trim();
    var tel = document.getElementById('cmModalCelular').value.trim();
    var depto = document.getElementById('cmModalDepto').value;
    var ciudad = document.getElementById('cmModalCiudad').value.trim();
    var dir = document.getElementById('cmModalDireccion').value.trim();
    var notas = document.getElementById('cmModalNotas') ? document.getElementById('cmModalNotas').value.trim() : '';

    sendColagenoOrder({
      nombre: nombre,
      tel: tel,
      depto: depto,
      ciudad: ciudad,
      dir: dir,
      notas: notas,
      pack: cmActivePackName,
      price: cmActivePrice,
      variantId: cmActivePackId
    });
  }

  function sendColagenoOrder(data) {
    var msg = "🌊 *¡HOLA WORLD TV! Deseo realizar mi pedido Contraentrega de COLÁGENO MARINO:*\n\n" +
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

  document.addEventListener('DOMContentLoaded', function() {
    syncColagenoPackUI();
  });
</script>
'''

full_snippet = "\n\n".join(compiled_body) + "\n\n" + modal_and_js

with open("shopify-theme/snippets/landing-colageno-marino.liquid", "w", encoding="utf-8") as f:
    f.write(full_snippet.strip() + "\n")

print(f"Created shopify-theme/snippets/landing-colageno-marino.liquid successfully ({len(full_snippet)} bytes)!")
