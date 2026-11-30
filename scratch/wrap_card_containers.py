import glob, re, os

# Target sections
landing_prefixes = ['cs-', 'ml-', 'res-', 'ino-', 'ama-', 'cit-', 'cm-', 'sf-', 'cnx-']
sections = [f for f in glob.glob('shopify-theme/sections/*.liquid') if any(os.path.basename(f).startswith(p) for p in landing_prefixes)]

print(f"Enhancing card/bullet conditionals in {len(sections)} files...")

for filepath in sections:
    content = open(filepath, 'r', encoding='utf-8').read()
    orig = content
    
    # 1. Trust badge cards (cs-badges, ml-credentials, etc.)
    # Pattern: <div class="...badge-card"> ... <strong>{{ section.settings.trustX_title }}</strong> ... </div>
    for num in range(1, 7):
        # If not already wrapped
        t_var = f"trust{num}_title"
        if t_var in content:
            # check if <div class="...card..."> before this has {% if section.settings.trustX_title != blank %}
            pattern = re.compile(r'([ \t]*)(<div class="[^"]*(?:badge-card|trust-item|cred-card)[^"]*">)(.*?' + t_var + r'.*?<\/div>)', re.DOTALL)
            m = pattern.search(content)
            if m:
                card_str = m.group(0)
                if f"section.settings.{t_var} != blank" not in card_str[:120]:
                    wrapped = f"{{% if section.settings.{t_var} != blank %}}\n{card_str}\n{{% endif %}}"
                    content = content.replace(card_str, wrapped)

    # 2. FAQ items: <div class="...faq-item..."> ... faqX_q ... </div> or <details class="...faq-item..."> ... </details>
    for num in range(1, 10):
        for q_var in [f"faq{num}_q", f"q{num}", f"faq_{num}_q", f"question_{num}"]:
            if q_var in content:
                # Wrap item
                pattern = re.compile(r'([ \t]*)(<(?:div|details) class="[^"]*faq-item[^"]*">)(.*?' + q_var + r'.*?<\/(?:div|details)>)', re.DOTALL)
                m = pattern.search(content)
                if m:
                    faq_str = m.group(0)
                    if f"section.settings.{q_var} != blank" not in faq_str[:120]:
                        wrapped = f"{{% if section.settings.{q_var} != blank %}}\n{faq_str}\n{{% endif %}}"
                        content = content.replace(faq_str, wrapped)

    # 3. Ingredient cards: <div class="...ing-card..."> ... ingX_title ... </div>
    for num in range(1, 10):
        for ing_var in [f"ing{num}_title", f"ing_{num}_title"]:
            if ing_var in content:
                pattern = re.compile(r'([ \t]*)(<div class="[^"]*ing-card[^"]*">)(.*?' + ing_var + r'.*?<\/div>)', re.DOTALL)
                m = pattern.search(content)
                if m:
                    ing_str = m.group(0)
                    if f"section.settings.{ing_var} != blank" not in ing_str[:120]:
                        wrapped = f"{{% if section.settings.{ing_var} != blank %}}\n{ing_str}\n{{% endif %}}"
                        content = content.replace(ing_str, wrapped)

    # 4. Review cards: <div class="...review-card..."> ... rX_author / revX_author / author ... </div>
    for num in range(1, 10):
        for r_var in [f"r{num}_author", f"rev{num}_author", f"review{num}_author", f"r{num}_text", f"rev{num}_text"]:
            if r_var in content:
                pattern = re.compile(r'([ \t]*)(<div class="[^"]*review-card[^"]*">)(.*?' + r_var + r'.*?<\/div>)', re.DOTALL)
                m = pattern.search(content)
                if m:
                    r_str = m.group(0)
                    if f"section.settings.{r_var} != blank" not in r_str[:120]:
                        wrapped = f"{{% if section.settings.{r_var} != blank %}}\n{r_str}\n{{% endif %}}"
                        content = content.replace(r_str, wrapped)
                        break

    # 5. Routine / Steps cards: <div class="...step-card..."> ... stepX_title ... </div>
    for num in range(1, 10):
        for step_var in [f"step{num}_title", f"step_{num}_title"]:
            if step_var in content:
                pattern = re.compile(r'([ \t]*)(<div class="[^"]*step-card[^"]*">)(.*?' + step_var + r'.*?<\/div>)', re.DOTALL)
                m = pattern.search(content)
                if m:
                    s_str = m.group(0)
                    if f"section.settings.{step_var} != blank" not in s_str[:120]:
                        wrapped = f"{{% if section.settings.{step_var} != blank %}}\n{s_str}\n{{% endif %}}"
                        content = content.replace(s_str, wrapped)

    # 6. Timeline cards: <div class="...timeline-card..."> ... timeX_title ... </div>
    for num in range(1, 10):
        for time_var in [f"time{num}_title", f"time_{num}_title"]:
            if time_var in content:
                pattern = re.compile(r'([ \t]*)(<div class="[^"]*timeline-card[^"]*">)(.*?' + time_var + r'.*?<\/div>)', re.DOTALL)
                m = pattern.search(content)
                if m:
                    t_str = m.group(0)
                    if f"section.settings.{time_var} != blank" not in t_str[:120]:
                        wrapped = f"{{% if section.settings.{time_var} != blank %}}\n{t_str}\n{{% endif %}}"
                        content = content.replace(t_str, wrapped)

    # 7. Comparison lists <li>...</li>
    for num in range(1, 10):
        for p_var in [f"bad_point_{num}", f"good_point_{num}", f"point_{num}"]:
            if p_var in content:
                pattern = re.compile(r'([ \t]*)(<li>.*?section\.settings\.' + p_var + r'.*?<\/li>)', re.DOTALL)
                m = pattern.search(content)
                if m:
                    li_str = m.group(0)
                    if f"section.settings.{p_var} != blank" not in li_str[:100]:
                        wrapped = f"{{% if section.settings.{p_var} != blank %}}\n{li_str}\n{{% endif %}}"
                        content = content.replace(li_str, wrapped)

    # 8. Pricing package perks: <li>...p1_perkX...</li>
    for p_num in range(1, 4):
        for perk_num in range(1, 8):
            perk_var = f"p{p_num}_perk{perk_num}"
            if perk_var in content:
                pattern = re.compile(r'([ \t]*)(<li>.*?section\.settings\.' + perk_var + r'.*?<\/li>)', re.DOTALL)
                m = pattern.search(content)
                if m:
                    li_str = m.group(0)
                    if f"section.settings.{perk_var} != blank" not in li_str[:100]:
                        wrapped = f"{{% if section.settings.{perk_var} != blank %}}\n{li_str}\n{{% endif %}}"
                        content = content.replace(li_str, wrapped)

    # 9. Benefit / Problem cards (card1_title, card2_title, card3_title)
    for num in range(1, 6):
        c_var = f"card{num}_title"
        if c_var in content:
            pattern = re.compile(r'([ \t]*)(<div class="[^"]*(?:card-mechanism|benefit-card|problem-card)[^"]*">)(.*?' + c_var + r'.*?<\/div>)', re.DOTALL)
            m = pattern.search(content)
            if m:
                c_str = m.group(0)
                if f"section.settings.{c_var} != blank" not in c_str[:120]:
                    wrapped = f"{{% if section.settings.{c_var} != blank %}}\n{c_str}\n{{% endif %}}"
                    content = content.replace(c_str, wrapped)

    if content != orig:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        print("Updated card/bullet wrappers in:", os.path.basename(filepath))

print("Finished wrapping cards and bullets!")

