import re, os, glob, json

# ==============================================================================
# PART 1: FIX STACKED IFs IN EXISTING RICH SECTIONS
# ==============================================================================

def fix_absorption(path):
    with open(path, 'r', encoding='utf-8') as f:
        c = f.read()
    # Replace grid content
    grid_pattern = re.compile(r'<div class="cs-absorption-grid">.*?<\/div>\s*<\/section>', re.DOTALL)
    new_grid = """<div class="cs-absorption-grid">
    {% if section.settings.card1_title != blank %}
      <div class="cs-card-mechanism">
        <div class="cs-mech-icon-box pill">
          <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#F87171" stroke-width="2.2"><path d="m10.5 20.5 10-10a4.95 4.95 0 1 0-7-7l-10 10a4.95 4.95 0 1 0 7 7Z"></path><path d="m8.5 8.5 7 7"></path></svg>
        </div>
        <h3>{{ section.settings.card1_title }}</h3>
        {% if section.settings.card1_desc != blank %}
          <p>{{ section.settings.card1_desc }}</p>
        {% endif %}
      </div>
    {% endif %}

    {% if section.settings.card2_title != blank %}
      <div class="cs-card-mechanism featured">
        {% if section.settings.card2_badge != blank %}
          <span class="cs-mech-badge-top">
            <svg width="11" height="11" viewBox="0 0 24 24" fill="currentColor" style="vertical-align:-1px; margin-right:3px;"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"></polygon></svg>
            {{ section.settings.card2_badge }}
          </span>
        {% endif %}
        <div class="cs-mech-icon-box liquid">
          <svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="#38BDF8" stroke-width="2.3"><path d="M12 2.69l5.66 5.66a8 8 0 1 1-11.31 0z"></path></svg>
        </div>
        <h3>{{ section.settings.card2_title }}</h3>
        {% if section.settings.card2_desc != blank %}
          <p>{{ section.settings.card2_desc }}</p>
        {% endif %}
      </div>
    {% endif %}

    {% if section.settings.card3_title != blank %}
      <div class="cs-card-mechanism">
        <div class="cs-mech-icon-box powder">
          <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#94A3B8" stroke-width="2.2"><path d="M4.5 3h15"></path><path d="M6 3v16a2 2 0 0 0 2 2h8a2 2 0 0 0 2-2V3"></path><path d="M6 14h12"></path></svg>
        </div>
        <h3>{{ section.settings.card3_title }}</h3>
        {% if section.settings.card3_desc != blank %}
          <p>{{ section.settings.card3_desc }}</p>
        {% endif %}
      </div>
    {% endif %}
  </div>
</section>"""
    c = grid_pattern.sub(new_grid, c)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(c)
    print("Fixed absorption in", path)

def fix_cards_simple(path, container_class, card_class, title_prefix, num_cards, icon_tags):
    with open(path, 'r', encoding='utf-8') as f:
        c = f.read()
    # Unstack consecutive {% if section.settings.X != blank %}
    c = re.sub(r'(\{% if section\.settings\.[^%]+%\}\s*)+', '', c)
    # But let's be cleaner: we can rewrite the grid block directly
    pass

print("Part 1 functions ready")

