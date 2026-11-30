import json, re

# CITRATO FAQ
cit_faqs = [
    ("¿Por qué el Citrato de Magnesio líquido es superior a las pastillas o cápsulas?", "Al encontrarse ya disuelto y ligado al ácido cítrico orgánico, tu organismo lo absorbe hasta 3 veces más rápido en el intestino sin necesidad de romper comprimidos compactos ni provocar irritación estomacal."),
    ("¿A qué hora del día es mejor tomarlo?", "El momento más recomendado es en la noche, entre 30 y 45 minutos antes de acostarse. La manzanilla y el magnesio trabajan juntos para inducir el descanso y relajar la musculatura."),
    ("¿Cuenta con Registro Sanitario INVIMA en Colombia?", "Sí, cuenta con Registro Sanitario Oficial vigente emitido por el INVIMA, garantizando pureza, seguridad alimentaria y calidad farmacéutica en todos sus ingredientes."),
    ("¿En cuántos días comienzo a sentir los efectos?", "La relajación muscular y el alivio de la tensión se perciben desde las primeras tomas. La regularización del ciclo de sueño profundo y la disminución de calambres suelen consolidarse entre los primeros 5 y 10 días de uso continuo."),
    ("¿Cómo funciona la entrega y el pago contraentrega?", "Despachamos de inmediato con transportadoras oficiales (Envía, Coordinadora, Servientrega) con envío 100% gratis. En 24 a 48 horas hábiles recibes en la puerta de tu hogar y pagas en efectivo al mensajero.")
]

# COLAGENO FAQ
cm_faqs = [
    ("¿Qué diferencia tiene el Colágeno Marino frente al colágeno bovino común?", "El colágeno marino de tipo I posee péptidos con un peso molecular mucho menor que el colágeno bovino o porcino. Esto se traduce en una biodisponibilidad y tasa de asimilación hasta 1.5 veces más rápida en articulaciones, cartílagos y dermis."),
    ("¿Cómo y a qué hora se debe tomar?", "Toma una copa dosificadora (15 ml) al día, preferiblemente en la mañana en ayunas o antes de la primera comida. Puedes tomarlo directamente o diluido en medio vaso de agua o jugo natural."),
    ("¿Tiene Registro Sanitario Oficial INVIMA?", "Sí, cuenta con Registro Sanitario Vigente expedido por el INVIMA en Colombia, certificando los más altos estándares de inocuidad y buenas prácticas de manufactura."),
    ("¿En cuánto tiempo se sienten los resultados?", "La disminución del dolor articular y el alivio de la rigidez matutina se notan usualmente entre los primeros 10 y 15 días. La hidratación dérmica y el fortalecimiento de uñas y cabello se consolidan a partir de la tercera semana de uso diario."),
    ("¿Cómo es la entrega y el pago contraentrega?", "Haces tu pedido en el formulario, te enviamos el producto con flete 100% gratuito por Servientrega, Envía o Coordinadora, y le pagas al repartidor en efectivo cuando lo recibas en tus manos.")
]

# AMALAKI FAQ
ama_faqs = [
    ("¿Cómo se debe tomar Amalaki y cuánto dura cada frasco?", "Toma 1 copa dosificadora (15 ml a 20 ml) una vez al día, preferiblemente en la mañana en ayunas o antes del almuerzo. Puedes consumirlo directamente o diluirlo en medio vaso de agua. Cada frasco rinde aproximadamente de 25 a 30 días de tratamiento continuo."),
    ("¿Tiene Registro Sanitario Oficial INVIMA?", "Sí, cuenta con Registro Sanitario Vigente expedido por el INVIMA en Colombia, certificando que es un producto apto para consumo humano con altos estándares de calidad, seguridad y buenas prácticas de manufactura."),
    ("¿En cuánto tiempo se comienzan a notar los resultados?", "El aumento de energía vital, la ligereza digestiva y la sensación de bienestar general se perciben desde la primera semana. Los beneficios antioxidantes en luminosidad de la piel, vitalidad capilar y fortalecimiento inmune se consolidan entre los 20 y 30 días de consumo constante."),
    ("¿Tiene azúcares añadidos o calorías vacías?", "No. Amalaki está formulado libre de azúcar refinada añadida, con un perfil nutricional limpio apto para quienes cuidan su glucosa, peso y salud metabólica diaria."),
    ("¿Cómo es el proceso de entrega y pago en casa?", "Diligencias el formulario con tus datos. Nosotros despachamos inmediatamente por transportadora oficial (Envía, Coordinadora o Servientrega). En un plazo de 24 a 48 horas en ciudades principales recibes tu producto y le pagas en efectivo al repartidor.")
]

# SERUM FAQ
sf_faqs = [
    ("¿En cuánto tiempo se empiezan a notar los resultados?", "Desde la primera aplicación notarás la piel más hidratada, suave y con un resplandor inmediato gracias al ácido hialurónico y su base dermo-ligera. Los cambios en manchas, tono uniforme y firmeza suelen ser muy visibles a partir de la segunda y tercera semana de uso diario continuo."),
    ("¿Es apto para pieles grasas o con tendencia a acné?", "¡Totalmente! Su formulación fue desarrollada sobre una base ultraligera 100% libre de aceites comedogénicos. Se absorbe en menos de 30 segundos sin obstruir poros ni generar brotes, siendo ideal para pieles mixtas, grasas, normales o secas."),
    ("¿Se puede usar tanto de día como de noche?", "Sí, de hecho es lo recomendado para acelerar los resultados. En la mañana protege contra los radicales libres y la polución del día (recuerda sellar siempre con protector solar FPS 50+), y en la noche estimula la reparación celular y la regeneración de colágeno mientras descansas."),
    ("¿Tiene registro sanitario oficial en Colombia?", "Sí, cuenta con Registro Sanitario Notificación Sanitaria Obligatoria expedida por el INVIMA en Colombia, fabricado bajo estrictas normas de Buenas Prácticas de Manufactura (BPM) cosmecéutica."),
    ("¿Cómo se realiza el pago contraentrega?", "Diligencias tu formulario aquí en la página, despachamos tu pedido por transportadora oficial (Servientrega, Envía o Inter Rapidísimo) y cuando el mensajero llegue a tu casa u oficina, le pagas el valor exacto en efectivo. ¡Cero riesgo para ti!")
]

def update_faq_section(filepath, prefix, faqs, is_details=True):
    content = open(filepath).read()
    
    # Generate Liquid items
    items_liquid = []
    settings_schema = []
    
    for i, (q, a) in enumerate(faqs, 1):
        if is_details:
            items_liquid.append(f"""      {{% if section.settings.faq{i}_q != blank %}}
      <details class="{prefix}-faq-item">
        <summary>{{{{ section.settings.faq{i}_q }}}}</summary>
        <div class="{prefix}-faq-answer">
          <p>{{{{ section.settings.faq{i}_a }}}}</p>
        </div>
      </details>
      {{% endif %}}""")
        else:
            items_liquid.append(f"""      {{% if section.settings.faq{i}_q != blank %}}
      <div class="{prefix}-faq-item">
        <button type="button" class="{prefix}-faq-question" onclick="toggle{prefix.capitalize()}Faq(this)">
          <span>{{{{ section.settings.faq{i}_q }}}}</span>
          <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polyline points="6 9 12 15 18 9"></polyline></svg>
        </button>
        <div class="{prefix}-faq-answer">
          <p>{{{{ section.settings.faq{i}_a }}}}</p>
        </div>
      </div>
      {{% endif %}}""")
        
        settings_schema.append({
            "type": "text",
            "id": f"faq{i}_q",
            "label": f"Pregunta {i}",
            "default": q
        })
        settings_schema.append({
            "type": "textarea",
            "id": f"faq{i}_a",
            "label": f"Respuesta {i}",
            "default": a
        })

    # Replace FAQ list in content
    # Find container
    pattern = re.compile(rf'(<div class="{prefix}-faq-list">)(.*?)(<\/div>\s*<\/div>\s*<\/section>)', re.DOTALL)
    m = pattern.search(content)
    if not m:
        print("Could not find faq list in", filepath)
        return
    
    new_body = m.group(1) + "\n" + "\n\n".join(items_liquid) + "\n    " + m.group(3)
    content = content[:m.start()] + new_body + content[m.end():]
    
    # Now update schema
    schema_m = re.search(r'({%\s*schema\s*%})(.*?)({%\s*endschema\s*%})', content, re.DOTALL)
    if schema_m:
        schema = json.loads(schema_m.group(2))
        existing_ids = {s.get('id') for s in schema.get('settings', [])}
        for s in settings_schema:
            if s['id'] not in existing_ids:
                schema['settings'].append(s)
        
        new_schema_str = schema_m.group(1) + "\n" + json.dumps(schema, indent=2, ensure_ascii=False) + "\n" + schema_m.group(3)
        content = content[:schema_m.start()] + new_schema_str + content[schema_m.end():]
        
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    print("Successfully upgraded FAQ section:", filepath)

update_faq_section('shopify-theme/sections/cit-faq.liquid', 'cit', cit_faqs, is_details=True)
update_faq_section('shopify-theme/sections/cm-faq.liquid', 'cm', cm_faqs, is_details=True)
update_faq_section('shopify-theme/sections/ama-faq.liquid', 'ama', ama_faqs, is_details=True)
update_faq_section('shopify-theme/sections/sf-faq.liquid', 'sf', sf_faqs, is_details=False)

