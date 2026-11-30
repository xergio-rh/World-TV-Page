import json

# Define the default blocks that will be pre-populated in config/settings_data.json
default_blocks = {
    # 1. Hero benefits (4 blocks)
    "hb_1": {
        "type": "hero_benefit",
        "settings": {
            "icon": "bone",
            "text": "Protege y flexibiliza tus articulaciones",
            "bg_color": "",
            "text_color": ""
        }
    },
    "hb_2": {
        "type": "hero_benefit",
        "settings": {
            "icon": "utensils",
            "text": "Solo 1 dosis diaria, cero pastillas duras",
            "bg_color": "",
            "text_color": ""
        }
    },
    "hb_3": {
        "type": "hero_benefit",
        "settings": {
            "icon": "shield",
            "text": "Aval oficial INVIMA RSA-0012879-2021",
            "bg_color": "",
            "text_color": ""
        }
    },
    "hb_4": {
        "type": "hero_benefit",
        "settings": {
            "icon": "leaf",
            "text": "Sabor a uva natural · 0% azúcar añadida",
            "bg_color": "",
            "text_color": ""
        }
    },

    # 2. Ingredients (5 blocks)
    "ing_1": {
        "type": "ingredient_card",
        "settings": {
            "default_img": "cloruro.png",
            "title": "Cloruro de Magnesio",
            "desc": "Mineral maestro que fija el calcio óseo, previene calambres nocturnos y disuelve la sobrecarga muscular acumulada."
        }
    },
    "ing_2": {
        "type": "ingredient_card",
        "settings": {
            "default_img": "colageno.png",
            "title": "Colágeno Hidrolizado",
            "desc": "Aporta los componentes estructurales para lubricar articulaciones, amortiguar impactos y restaurar cartílagos desgastados."
        }
    },
    "ing_3": {
        "type": "ingredient_card",
        "settings": {
            "default_img": "complejoB.png",
            "title": "Complejo B (B1, B2, B6, B12)",
            "desc": "Complejo neuroprotector que reduce la fatiga física, protege las terminaciones nerviosas y apoya la recuperación motriz."
        }
    },
    "ing_4": {
        "type": "ingredient_card",
        "settings": {
            "default_img": "extractodete.png",
            "title": "Extracto de Té Verde",
            "desc": "Elevada concentración de polifenoles antioxidantes que combaten el daño oxidativo y previenen el deterioro articular prematuro."
        }
    },
    "ing_5": {
        "type": "ingredient_card",
        "settings": {
            "default_img": "uba.png",
            "title": "Delicioso Sabor a Uva Natural",
            "desc": "Sabor agradable y refrescante. Cero regusto químico amargo, 100% amigable con tu digestión y libre de azúcares."
        }
    },

    # 3. Kits (3 blocks)
    "kit_1": {
        "type": "kit_package",
        "settings": {
            "pkg_id": 1,
            "variant_id": "46782984323246",
            "default_img": "cloruro_pkg_1.png",
            "badge_text": "OPCIÓN INDIVIDUAL · 30 DÍAS",
            "badge_bg": "#f1f5f9",
            "badge_color": "#334155",
            "title": "1 Frasco Colasteel",
            "subtitle": "Fase de inicio para 30 tomas (500 ml)",
            "modal_subtitle": "Tratamiento para 30 días · 30 tomas (500 ml)",
            "price": "$101.031",
            "price_color": "#0f172a",
            "old_price": "$127.500",
            "savings_text": "Ahorras $26.469 (21% OFF)",
            "btn_text": "COMPRAR AHORA",
            "is_featured": false,
            "use_green_btn": false
        }
    },
    "kit_2": {
        "type": "kit_package",
        "settings": {
            "pkg_id": 2,
            "variant_id": "46782984356014",
            "default_img": "cloruro_pkg_2.png",
            "badge_text": "🔥 RECOMENDADO · 60 DÍAS",
            "badge_bg": "#dbeafe",
            "badge_color": "#1d4ed8",
            "title": "Paquete x 2 Frascos",
            "subtitle": "Ideal para consolidar alivio y flexibilidad ($89.900 c/u)",
            "modal_subtitle": "RECOMENDADO · 60 días · Ahorras $75.200",
            "price": "$179.800",
            "price_color": "#1d4ed8",
            "old_price": "$255.000",
            "savings_text": "Ahorras $75.200 (30% OFF · $89.900 c/u)",
            "btn_text": "COMPRAR AHORA",
            "is_featured": true,
            "use_green_btn": true
        }
    },
    "kit_3": {
        "type": "kit_package",
        "settings": {
            "pkg_id": 3,
            "variant_id": "46782984388782",
            "default_img": "cloruro_pkg_3.png",
            "badge_text": "MÁXIMO AHORRO · 90 DÍAS",
            "badge_bg": "#dcfce7",
            "badge_color": "#166534",
            "title": "Paquete x 3 Frascos",
            "subtitle": "Nutrición articular intensiva y duradera ($73.750 c/u)",
            "modal_subtitle": "MÁXIMO AHORRO · 90 días · Ahorras $161.250",
            "price": "$221.250",
            "price_color": "#0f172a",
            "old_price": "$382.500",
            "savings_text": "Máximo Ahorro: $161.250 (42% OFF · $73.750 c/u)",
            "btn_text": "COMPRAR AHORA",
            "is_featured": false,
            "use_green_btn": false
        }
    },

    # 4. Reviews / Comments (12 blocks)
    "rev_1": {
        "type": "review_item",
        "settings": {
            "row": "1",
            "avatar_preset": "person_man1",
            "name": "Hernando Patiño",
            "city": "Cliente verificado · Medellín",
            "quote": "Subir las escaleras de mi segundo piso era un suplicio para mis tobillos. Llevo un mes tomando mi copita cada mañana y ahora bajo a caminar al parque sin esa rigidez que me frenaba.",
            "stars": 5
        }
    },
    "rev_2": {
        "type": "review_item",
        "settings": {
            "row": "1",
            "avatar_preset": "pet_dog1",
            "name": "Claudia Patricia Morales",
            "city": "Cliente verificado · Bogotá",
            "quote": "Ya puedo salir a pasear a mi perro Toby todas las mañanas sin que me traqueen las rodillas. El sabor a uva pasa súper rico con agua fría y no cae nada pesado al estómago.",
            "stars": 5
        }
    },
    "rev_3": {
        "type": "review_item",
        "settings": {
            "row": "1",
            "avatar_preset": "family1",
            "name": "Gloria Inés Aristizábal",
            "city": "Cliente verificado · Manizales",
            "quote": "Compré la promoción de 3 frascos para compartir con mi esposo. Nos encantó que no toca tragar cápsulas gigantes ni batir polvos que dejan grumos. Se siente la energía desde la primera semana.",
            "stars": 5
        }
    },
    "rev_4": {
        "type": "review_item",
        "settings": {
            "row": "1",
            "avatar_preset": "landscape_mountain",
            "name": "Mauricio Valderrama",
            "city": "Cliente verificado · Bucaramanga",
            "quote": "Trabajo manejando camión varias horas al día y terminaba con la espalda baja tiesa. Desde que empecé el tratamiento con Colasteel duermo de corrido y amanezco mucho más suelto.",
            "stars": 5
        }
    },
    "rev_5": {
        "type": "review_item",
        "settings": {
            "row": "1",
            "avatar_preset": "person_senior_woman",
            "name": "Esperanza Quintero",
            "city": "Cliente verificado · Pereira",
            "quote": "A mis 64 años había probado de todo para el desgaste en las manos al tejer. Este jarabe me devolvió la agilidad en los dedos y el mensajero fue muy amable al entregármelo en la puerta.",
            "stars": 5
        }
    },
    "rev_6": {
        "type": "review_item",
        "settings": {
            "row": "1",
            "avatar_preset": "person_woman1",
            "name": "Andrés Felipe Castaño",
            "city": "Cliente verificado · Barranquilla",
            "quote": "Se lo regalé a mis papás y quedaron tan encantados que ya vamos por el segundo pedido. El pago contraentrega nos dio total tranquilidad porque revisamos la caja antes de pagar.",
            "stars": 5
        }
    },
    "rev_7": {
        "type": "review_item",
        "settings": {
            "row": "2",
            "avatar_preset": "pet_cat1",
            "name": "Yolanda Becerra",
            "city": "Cliente verificado · Ibagué",
            "quote": "Los calambres nocturnos en las pantorrillas no me dejaban descansar bien. Apenas llevaba diez días tomándolo en ayunas y el alivio muscular fue impresionante. Vale cada peso.",
            "stars": 5
        }
    },
    "rev_8": {
        "type": "review_item",
        "settings": {
            "row": "2",
            "avatar_preset": "person_senior_man",
            "name": "Álvaro José Mejía",
            "city": "Cliente verificado · Armenia",
            "quote": "Me daba desconfianza pedir por internet, pero me escribieron al WhatsApp con el número de guía y en dos días estaba en mi casa. La fórmula líquida se absorbe muchísimo mejor.",
            "stars": 5
        }
    },
    "rev_9": {
        "type": "review_item",
        "settings": {
            "row": "2",
            "avatar_preset": "landscape_beach",
            "name": "Sandra Milena Vargas",
            "city": "Cliente verificado · Cartagena",
            "quote": "Hago caminatas frente al mar y sentía punzadas constantes en la cadera. Con el paquete dúo de Colasteel recuperé el ritmo y ya no siento ese cansancio pesado al terminar el día.",
            "stars": 5
        }
    },
    "rev_10": {
        "type": "review_item",
        "settings": {
            "row": "2",
            "avatar_preset": "person_man2",
            "name": "Guillermo León Henao",
            "city": "Cliente verificado · Villavicencio",
            "quote": "Lo que más destaco es que no tiene azúcar añadida y cuenta con su registro INVIMA claro en la etiqueta. Uno siente las articulaciones lubricadas y menos inflamadas al levantarse.",
            "stars": 5
        }
    },
    "rev_11": {
        "type": "review_item",
        "settings": {
            "row": "2",
            "avatar_preset": "pet_dog2",
            "name": "Beatriz Eugenia Salazar",
            "city": "Cliente verificado · Santa Marta",
            "quote": "Mi traumatólogo me sugirió complementar con magnesio y colágeno. Encontrar ambos activos juntos en versión líquida fue lo máximo; ya no olvido mi toma diaria porque sabe delicioso.",
            "stars": 5
        }
    },
    "rev_12": {
        "type": "review_item",
        "settings": {
            "row": "2",
            "avatar_preset": "person_woman2",
            "name": "Diana Marcela Rincón",
            "city": "Cliente verificado · Cúcuta",
            "quote": "Paso ocho horas frente al computador y el dolor de cuello y hombros era diario. Con una sola cucharada cada mañana me siento más descansada, vital y con mucha mejor movilidad.",
            "stars": 5
        }
    },

    # 5. Comparison table rows (6 blocks)
    "row_1": {
        "type": "table_row",
        "settings": {
            "feature": "Fórmula 100% líquida de absorción inmediata",
            "colasteel_yes": True,
            "others_yes": False
        }
    },
    "row_2": {
        "type": "table_row",
        "settings": {
            "feature": "5 activos funcionales en sinergia",
            "colasteel_yes": True,
            "others_yes": False
        }
    },
    "row_3": {
        "type": "table_row",
        "settings": {
            "feature": "Calidad oficial INVIMA RSA-0012879-2021",
            "colasteel_yes": True,
            "others_yes": False
        }
    },
    "row_4": {
        "type": "table_row",
        "settings": {
            "feature": "Sabor natural a uva 0% azúcar añadida",
            "colasteel_yes": True,
            "others_yes": False
        }
    },
    "row_5": {
        "type": "table_row",
        "settings": {
            "feature": "Pagas en efectivo al recibir en casa",
            "colasteel_yes": True,
            "others_yes": False
        }
    },
    "row_6": {
        "type": "table_row",
        "settings": {
            "feature": "Despacho prioritario gratis a toda Colombia",
            "colasteel_yes": True,
            "others_yes": False
        }
    },

    # 6. FAQ Questions (7 blocks)
    "faq_1": {
        "type": "faq_question",
        "settings": {
            "question": "¿Qué beneficios específicos aporta la fórmula de Colasteel?",
            "answer": "Es un tratamiento líquido de alta biodisponibilidad que combina Cloruro de Magnesio puro, Colágeno Hidrolizado, Complejo B y extractos naturales para cuidar articulaciones, huesos y músculos.",
            "open_default": True
        }
    },
    "faq_2": {
        "type": "faq_question",
        "settings": {
            "question": "¿Cuál es el modo de consumo y dosis recomendada?",
            "answer": "Toma 1 cucharada dosificadora (15 ml) al día, preferiblemente por la mañana. Al ser una fórmula 100% líquida con agradable sabor a uva natural, puedes tomarla pura o diluida en medio vaso de agua o jugo sin dejar grumos.",
            "open_default": False
        }
    },
    "faq_3": {
        "type": "faq_question",
        "settings": {
            "question": "¿A partir de qué momento se percibe el alivio?",
            "answer": "La mayoría de usuarios perciben menor rigidez matutina y mayor descanso muscular desde las primeras 1 a 2 semanas. Para consolidar la nutrición y flexibilidad articular a largo plazo, se recomienda el tratamiento de 2 a 3 frascos (60 a 90 días).",
            "open_default": False
        }
    },
    "faq_4": {
        "type": "faq_question",
        "settings": {
            "question": "¿Existen contraindicaciones para su consumo?",
            "answer": "Es un suplemento dietario natural, libre de azúcar añadida y amigable con la digestión. No se recomienda en embarazo, lactancia ni menores de edad. Si presentas alguna condición médica o renal preexistente, consulta previamente con tu médico.",
            "open_default": False
        }
    },
    "faq_5": {
        "type": "faq_question",
        "settings": {
            "question": "¿Cuenta con certificación oficial sanitaria INVIMA?",
            "answer": "Sí. Colasteel cuenta con Registro Sanitario Oficial INVIMA RSA-0012879-2021 vigente en Colombia, lo cual respalda su calidad, pureza e inocuidad en cada frasco.",
            "open_default": False
        }
    },
    "faq_6": {
        "type": "faq_question",
        "settings": {
            "question": "¿Cómo funciona la forma de pago contra entrega?",
            "answer": "Realizas tu pedido hoy sin pagar por adelantado. Despachamos tu paquete gratis y solo abonas el valor en efectivo directamente al transportador en el momento en que recibes el producto en la puerta de tu casa.",
            "open_default": False
        }
    },
    "faq_7": {
        "type": "faq_question",
        "settings": {
            "question": "¿En cuántos días hábiles llega mi paquete?",
            "answer": "En ciudades principales la entrega toma de 1 a 3 días hábiles, y en municipios o poblaciones intermedias entre 3 y 5 días hábiles. Te enviamos el número de guía por WhatsApp para que sigas tu envío en tiempo real.",
            "open_default": False
        }
    }
}

print("Total pre-populated blocks:", len(default_blocks))
with open("scratch/default_colasteel_blocks.json", "w") as f:
    json.dump({"blocks": default_blocks, "block_order": list(default_blocks.keys())}, f, indent=2, ensure_ascii=False)

