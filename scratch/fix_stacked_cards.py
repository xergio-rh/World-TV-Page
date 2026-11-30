import re

def fix_cs_ingredients():
    path = 'shopify-theme/sections/cs-ingredients.liquid'
    with open(path) as f:
        c = f.read()
    
    # 1. Strip the stacked block
    c = re.sub(r'\{\% if section\.settings\.ing1_title != blank \%\}\s*\{\% if section\.settings\.ing2_title != blank \%\}\s*\{\% if section\.settings\.ing3_title != blank \%\}\s*\{\% if section\.settings\.ing4_title != blank \%\}\s*\{\% if section\.settings\.ing5_title != blank \%\}', '', c)
    # 2. Wrap each card cleanly
    for i in range(1, 6):
        old_card_head = f'<div class="cs-ing-card">\n      {{% if section.settings.ing{i}_image != blank %}}'
        new_card_head = f'{{% if section.settings.ing{i}_title != blank %}}\n    <div class="cs-ing-card">\n      {{% if section.settings.ing{i}_image != blank %}}'
        c = c.replace(old_card_head, new_card_head)
    with open(path, 'w') as f:
        f.write(c)
    print("Fixed cs-ingredients.liquid")

def fix_ml_benefits():
    path = 'shopify-theme/sections/ml-benefits.liquid'
    with open(path) as f:
        c = f.read()
    c = re.sub(r'\{\% if section\.settings\.card1_title != blank \%\}\s*\{\% if section\.settings\.card2_title != blank \%\}\s*\{\% if section\.settings\.card3_title != blank \%\}', '', c)
    c = c.replace('<!-- Card 1: Café Tradicional -->\n    <div class="ml-benefit-card">', '<!-- Card 1: Café Tradicional -->\n    {% if section.settings.card1_title != blank %}\n    <div class="ml-benefit-card">')
    c = c.replace('<!-- Card 2: Melena de León Cappuccino (Featured) -->\n    <div class="ml-benefit-card featured"', '<!-- Card 2: Melena de León Cappuccino (Featured) -->\n    {% if section.settings.card2_title != blank %}\n    <div class="ml-benefit-card featured"')
    c = c.replace('<!-- Card 3: Pastillas Genéricas -->\n    <div class="ml-benefit-card">', '<!-- Card 3: Pastillas Genéricas -->\n    {% if section.settings.card3_title != blank %}\n    <div class="ml-benefit-card">')
    with open(path, 'w') as f:
        f.write(c)
    print("Fixed ml-benefits.liquid")

def fix_res_benefits():
    path = 'shopify-theme/sections/res-benefits.liquid'
    with open(path) as f:
        c = f.read()
    c = re.sub(r'\{\% if section\.settings\.card1_title != blank \%\}\s*\{\% if section\.settings\.card2_title != blank \%\}\s*\{\% if section\.settings\.card3_title != blank \%\}', '', c)
    c = c.replace('<!-- Card 1: Oxidación celular -->\n    <div class="res-benefit-card">', '<!-- Card 1: Oxidación celular -->\n    {% if section.settings.card1_title != blank %}\n    <div class="res-benefit-card">')
    c = c.replace('<!-- Card 2: Resveratrol Líquido (Featured) -->\n    <div class="res-benefit-card featured">', '<!-- Card 2: Resveratrol Líquido (Featured) -->\n    {% if section.settings.card2_title != blank %}\n    <div class="res-benefit-card featured">')
    c = c.replace('<!-- Card 3: Cápsulas genéricas -->\n    <div class="res-benefit-card">', '<!-- Card 3: Cápsulas genéricas -->\n    {% if section.settings.card3_title != blank %}\n    <div class="res-benefit-card">')
    with open(path, 'w') as f:
        f.write(c)
    print("Fixed res-benefits.liquid")

def fix_cod_steps(path, prefix):
    with open(path) as f:
        c = f.read()
    c = re.sub(r'\{\% if section\.settings\.step1_title != blank \%\}\s*\{\% if section\.settings\.step2_title != blank \%\}\s*\{\% if section\.settings\.step3_title != blank \%\}', '', c)
    c = c.replace(f'<!-- Paso 1 -->\n    <div class="{prefix}-cod-step-card">', f'<!-- Paso 1 -->\n    {{% if section.settings.step1_title != blank %}}\n    <div class="{prefix}-cod-step-card">')
    c = c.replace(f'<!-- Paso 2 -->\n    <div class="{prefix}-cod-step-card">', f'<!-- Paso 2 -->\n    {{% if section.settings.step2_title != blank %}}\n    <div class="{prefix}-cod-step-card">')
    c = c.replace(f'<!-- Paso 3 -->\n    <div class="{prefix}-cod-step-card">', f'<!-- Paso 3 -->\n    {{% if section.settings.step3_title != blank %}}\n    <div class="{prefix}-cod-step-card">')
    with open(path, 'w') as f:
        f.write(c)
    print(f"Fixed {path}")

def fix_cnx_ingredients():
    path = 'shopify-theme/sections/cnx-ingredients.liquid'
    with open(path) as f:
        c = f.read()
    c = re.sub(r'\{\% if section\.settings\.ing_1_title != blank \%\}\s*\{\% if section\.settings\.ing_2_title != blank \%\}\s*\{\% if section\.settings\.ing_3_title != blank \%\}\s*\{\% if section\.settings\.ing_4_title != blank \%\}\s*\{\% if section\.settings\.ing_5_title != blank \%\}', '', c)
    for i in range(1, 6):
        c = re.sub(rf'(<div class="cnx-ing-card">\s*<div class="cnx-ing-img-box">.*?alt="[^"]*".*?</div>\s*\{{% if section\.settings\.ing_{i}_title != blank %}})', rf'{{% if section.settings.ing_{i}_title != blank %}}\n    \1', c, count=1, flags=re.DOTALL)
    with open(path, 'w') as f:
        f.write(c)
    print("Fixed cnx-ingredients.liquid")

def fix_cs_routine():
    path = 'shopify-theme/sections/cs-routine.liquid'
    with open(path) as f:
        c = f.read()
    # routine steps
    c = re.sub(r'\{\% if section\.settings\.step2_title != blank \%\}\s*\{\% if section\.settings\.step3_title != blank \%\}', '', c)
    c = c.replace('<div class="cs-step-card">\n      <div class="cs-step-num">1</div>', '{% if section.settings.step1_title != blank %}\n    <div class="cs-step-card">\n      <div class="cs-step-num">1</div>')
    c = c.replace('<div class="cs-step-card">\n      <div class="cs-step-num">2</div>', '{% if section.settings.step2_title != blank %}\n    <div class="cs-step-card">\n      <div class="cs-step-num">2</div>')
    c = c.replace('<div class="cs-step-card">\n      <div class="cs-step-num">3</div>', '{% if section.settings.step3_title != blank %}\n    <div class="cs-step-card">\n      <div class="cs-step-num">3</div>')
    
    # timeline steps
    c = re.sub(r'\{\% if section\.settings\.time1_title != blank \%\}\s*\{\% if section\.settings\.time2_title != blank \%\}\s*\{\% if section\.settings\.time3_title != blank \%\}', '', c)
    c = c.replace('<div class="cs-timeline-card">\n      {% if section.settings.time1_pill != blank %}', '{% if section.settings.time1_title != blank %}\n    <div class="cs-timeline-card">\n      {% if section.settings.time1_pill != blank %}')
    c = c.replace('<div class="cs-timeline-card">\n      {% if section.settings.time2_pill != blank %}', '{% if section.settings.time2_title != blank %}\n    <div class="cs-timeline-card">\n      {% if section.settings.time2_pill != blank %}')
    c = c.replace('<div class="cs-timeline-card">\n      {% if section.settings.time3_pill != blank %}', '{% if section.settings.time3_title != blank %}\n    <div class="cs-timeline-card">\n      {% if section.settings.time3_pill != blank %}')
    with open(path, 'w') as f:
        f.write(c)
    print("Fixed cs-routine.liquid")

fix_cs_ingredients()
fix_ml_benefits()
fix_res_benefits()
fix_cod_steps('shopify-theme/sections/ml-cod-steps.liquid', 'ml')
fix_cod_steps('shopify-theme/sections/res-cod-steps.liquid', 'res')
fix_cod_steps('shopify-theme/sections/sf-cod-steps.liquid', 'sf')
fix_cnx_ingredients()
fix_cs_routine()

