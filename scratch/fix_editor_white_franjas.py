import re
import os

# 1. Update landing-colasteel.css
css_files = [
    "shopify-theme/assets/landing-colasteel.css",
    "assets/landing-colasteel.css"
]

for css_file in css_files:
    if not os.path.exists(css_file):
        continue
    with open(css_file, "r", encoding="utf-8") as f:
        css = f.read()

    # Change MainContent background from dark radial gradient to white
    css = re.sub(
        r'body\.is-landing-colasteel #MainContent\s*\{[^}]*background:[^;]+;[^}]*\}',
        '''body.is-landing-colasteel #MainContent {
  background: #FFFFFF !important;
  color: #0F172A !important;
  min-height: 100vh;
  position: relative;
  overflow: hidden;
  max-width: 100% !important;
  padding: 0 !important;
  margin: 0 !important;
}''',
        css
    )

    # Make sure .cs-card-mechanism base has white background and clean text
    css = re.sub(
        r'\.cs-card-mechanism\s*\{[^}]*background:[^;]+;[^}]*\}',
        '''.cs-card-mechanism {
  background: #FFFFFF !important;
  border: 1px solid #E2E8F0 !important;
  border-radius: 18px !important;
  padding: 28px 24px !important;
  box-shadow: 0 4px 20px -2px rgba(15, 23, 42, 0.06) !important;
  backdrop-filter: none !important;
  transition: transform 0.25s, border-color 0.25s;
  position: relative;
  color: #0F172A !important;
}''',
        css
    )

    # Base style overrides at the end to guarantee high contrast everywhere
    extra_guarantee = """

/* ============================================================================
   PERMANENT WHITE/LIGHT FRANJAS AND HIGH CONTRAST (THEME EDITOR & LIVE)
   ============================================================================ */
body.is-landing-colasteel #MainContent,
.cs-landing-wrapper {
  background: #FFFFFF !important;
  color: #0F172A !important;
}

.cs-hero-section {
  background: radial-gradient(120% 90% at 50% 0%, #0F2D6B 0%, #071330 45%, #030816 100%) !important;
  color: #FFFFFF !important;
}

.cs-franja-white,
.cs-absorption-section,
.cs-ingredients-section,
.cs-reviews-section,
.cs-faq-section {
  background-color: #FFFFFF !important;
  color: #0F172A !important;
}

.cs-franja-light,
.cs-comparison-section,
.cs-routine-section,
.cs-table-section {
  background-color: #F8FAFC !important;
  color: #0F172A !important;
}

.cs-section-title {
  color: #0F172A !important;
}

.cs-section-lead {
  color: #475569 !important;
}

.cs-card-mechanism,
.cs-ing-card,
.cs-step-card,
.cs-timeline-card,
.cs-review-card,
.cs-table-wrap,
.cs-faq-item,
.cs-compare-box {
  background: #FFFFFF !important;
  border: 1px solid #E2E8F0 !important;
  box-shadow: 0 4px 20px -2px rgba(15, 23, 42, 0.06) !important;
  border-radius: 18px !important;
  color: #0F172A !important;
  backdrop-filter: none !important;
}

.cs-card-mechanism h3,
.cs-ing-card h4,
.cs-step-card h4,
.cs-timeline-card h4,
.cs-faq-question,
.cs-compare-box h3 {
  color: #0F172A !important;
}

.cs-card-mechanism p,
.cs-ing-card p,
.cs-step-card p,
.cs-timeline-card p,
.cs-faq-answer,
.cs-review-card p {
  color: #475569 !important;
}

.cs-compare-box.bad {
  background: #FFF5F5 !important;
  border: 1px solid #FECACA !important;
}

.cs-compare-box.bad h3,
.cs-compare-box.bad .cs-compare-badge {
  color: #EF4444 !important;
}

.cs-compare-box.good {
  background: #F0FDF4 !important;
  border: 2px solid #10B981 !important;
}

.cs-compare-box.good h3,
.cs-compare-box.good .cs-compare-badge {
  color: #10B981 !important;
}

.cs-compare-list li {
  color: #1E293B !important;
}

.cs-compare-table th {
  background: #F1F5F9 !important;
  color: #0F172A !important;
}

.cs-compare-table td {
  background: #FFFFFF !important;
  color: #0F172A !important;
  font-weight: 600 !important;
}

.cs-compare-table td.cs-col-highlight {
  background: #F0F9FF !important;
  color: #0284C7 !important;
}
"""
    if "/* PERMANENT WHITE/LIGHT FRANJAS" not in css:
        css += extra_guarantee

    with open(css_file, "w", encoding="utf-8") as f:
        f.write(css)
    print(f"Updated {css_file}")

# 2. Update sections scoped styles
section_defaults = {
    "cs-absorption.liquid": {
        "bg": "#FFFFFF",
        "class": ".cs-absorption-section",
        "custom": """
  #shopify-section-{{ section.id }} { background-color: #FFFFFF !important; }
  #shopify-section-{{ section.id }} .cs-franja-white,
  #shopify-section-{{ section.id }} .cs-absorption-section { background-color: #FFFFFF !important; color: #0F172A !important; }
  #shopify-section-{{ section.id }} .cs-section-title { color: #0F172A !important; }
  #shopify-section-{{ section.id }} .cs-section-lead { color: #475569 !important; }
  #shopify-section-{{ section.id }} .cs-card-mechanism { background: #FFFFFF !important; border: 1px solid #E2E8F0 !important; box-shadow: 0 4px 20px -2px rgba(15, 23, 42, 0.06) !important; color: #0F172A !important; }
  #shopify-section-{{ section.id }} .cs-card-mechanism h3 { color: #0F172A !important; }
  #shopify-section-{{ section.id }} .cs-card-mechanism p { color: #475569 !important; }
  #shopify-section-{{ section.id }} .cs-card-mechanism.featured { background: linear-gradient(180deg, #F0F9FF 0%, #FFFFFF 100%) !important; border: 2px solid #0284C7 !important; }
"""
    },
    "cs-comparison.liquid": {
        "bg": "#F8FAFC",
        "class": ".cs-comparison-section",
        "custom": """
  #shopify-section-{{ section.id }} { background-color: #F8FAFC !important; }
  #shopify-section-{{ section.id }} .cs-franja-light,
  #shopify-section-{{ section.id }} .cs-comparison-section { background-color: #F8FAFC !important; color: #0F172A !important; }
  #shopify-section-{{ section.id }} .cs-section-title { color: #0F172A !important; }
  #shopify-section-{{ section.id }} .cs-section-lead { color: #475569 !important; }
  #shopify-section-{{ section.id }} .cs-compare-box { background: #FFFFFF !important; border: 1px solid #E2E8F0 !important; box-shadow: 0 4px 20px -2px rgba(15, 23, 42, 0.06) !important; color: #0F172A !important; }
  #shopify-section-{{ section.id }} .cs-compare-box.bad { background: #FFF5F5 !important; border: 1px solid #FECACA !important; }
  #shopify-section-{{ section.id }} .cs-compare-box.bad h3, #shopify-section-{{ section.id }} .cs-compare-box.bad .cs-compare-badge { color: #EF4444 !important; }
  #shopify-section-{{ section.id }} .cs-compare-box.good { background: #F0FDF4 !important; border: 2px solid #10B981 !important; }
  #shopify-section-{{ section.id }} .cs-compare-box.good h3, #shopify-section-{{ section.id }} .cs-compare-box.good .cs-compare-badge { color: #10B981 !important; }
  #shopify-section-{{ section.id }} .cs-compare-list li { color: #1E293B !important; }
"""
    },
    "cs-ingredients.liquid": {
        "bg": "#FFFFFF",
        "class": ".cs-ingredients-section",
        "custom": """
  #shopify-section-{{ section.id }} { background-color: #FFFFFF !important; }
  #shopify-section-{{ section.id }} .cs-franja-white,
  #shopify-section-{{ section.id }} .cs-ingredients-section { background-color: #FFFFFF !important; color: #0F172A !important; }
  #shopify-section-{{ section.id }} .cs-section-title { color: #0F172A !important; }
  #shopify-section-{{ section.id }} .cs-section-lead { color: #475569 !important; }
  #shopify-section-{{ section.id }} .cs-ing-card { background: #FFFFFF !important; border: 1px solid #E2E8F0 !important; box-shadow: 0 4px 20px -2px rgba(15, 23, 42, 0.06) !important; color: #0F172A !important; }
  #shopify-section-{{ section.id }} .cs-ing-card h4 { color: #0F172A !important; }
  #shopify-section-{{ section.id }} .cs-ing-card p { color: #475569 !important; }
"""
    },
    "cs-routine.liquid": {
        "bg": "#F8FAFC",
        "class": ".cs-routine-section",
        "custom": """
  #shopify-section-{{ section.id }} { background-color: #F8FAFC !important; }
  #shopify-section-{{ section.id }} .cs-franja-light,
  #shopify-section-{{ section.id }} .cs-routine-section { background-color: #F8FAFC !important; color: #0F172A !important; }
  #shopify-section-{{ section.id }} .cs-section-title { color: #0F172A !important; }
  #shopify-section-{{ section.id }} .cs-section-lead { color: #475569 !important; }
  #shopify-section-{{ section.id }} .cs-step-card,
  #shopify-section-{{ section.id }} .cs-timeline-card { background: #FFFFFF !important; border: 1px solid #E2E8F0 !important; box-shadow: 0 4px 20px -2px rgba(15, 23, 42, 0.06) !important; color: #0F172A !important; }
  #shopify-section-{{ section.id }} .cs-step-card h4, #shopify-section-{{ section.id }} .cs-timeline-card h4 { color: #0F172A !important; }
  #shopify-section-{{ section.id }} .cs-step-card p, #shopify-section-{{ section.id }} .cs-timeline-card p { color: #475569 !important; }
"""
    },
    "cs-reviews.liquid": {
        "bg": "#FFFFFF",
        "class": ".cs-reviews-section",
        "custom": """
  #shopify-section-{{ section.id }} { background-color: #FFFFFF !important; }
  #shopify-section-{{ section.id }} .cs-franja-white,
  #shopify-section-{{ section.id }} .cs-reviews-section { background-color: #FFFFFF !important; color: #0F172A !important; }
  #shopify-section-{{ section.id }} .cs-section-title { color: #0F172A !important; }
  #shopify-section-{{ section.id }} .cs-section-lead { color: #475569 !important; }
  #shopify-section-{{ section.id }} .cs-review-card { background: #FFFFFF !important; border: 1px solid #E2E8F0 !important; box-shadow: 0 4px 20px -2px rgba(15, 23, 42, 0.06) !important; color: #0F172A !important; }
  #shopify-section-{{ section.id }} .cs-review-author strong { color: #0F172A !important; }
  #shopify-section-{{ section.id }} .cs-review-author span { color: #64748B !important; }
  #shopify-section-{{ section.id }} .cs-review-card p { color: #334155 !important; }
"""
    },
    "cs-table.liquid": {
        "bg": "#F8FAFC",
        "class": ".cs-table-section",
        "custom": """
  #shopify-section-{{ section.id }} { background-color: #F8FAFC !important; }
  #shopify-section-{{ section.id }} .cs-franja-light,
  #shopify-section-{{ section.id }} .cs-table-section { background-color: #F8FAFC !important; color: #0F172A !important; }
  #shopify-section-{{ section.id }} .cs-section-title { color: #0F172A !important; }
  #shopify-section-{{ section.id }} .cs-section-lead { color: #475569 !important; }
  #shopify-section-{{ section.id }} .cs-table-wrap { background: #FFFFFF !important; border: 1px solid #E2E8F0 !important; box-shadow: 0 4px 20px -2px rgba(15, 23, 42, 0.06) !important; border-radius: 18px !important; }
  #shopify-section-{{ section.id }} .cs-compare-table th { background: #F1F5F9 !important; color: #0F172A !important; }
  #shopify-section-{{ section.id }} .cs-compare-table td { background: #FFFFFF !important; color: #0F172A !important; font-weight: 600 !important; }
  #shopify-section-{{ section.id }} .cs-compare-table td.cs-col-highlight { background: #F0F9FF !important; color: #0284C7 !important; }
"""
    },
    "cs-faq.liquid": {
        "bg": "#FFFFFF",
        "class": ".cs-faq-section",
        "custom": """
  #shopify-section-{{ section.id }} { background-color: #FFFFFF !important; }
  #shopify-section-{{ section.id }} .cs-franja-white,
  #shopify-section-{{ section.id }} .cs-faq-section { background-color: #FFFFFF !important; color: #0F172A !important; }
  #shopify-section-{{ section.id }} .cs-section-title { color: #0F172A !important; }
  #shopify-section-{{ section.id }} .cs-section-lead { color: #475569 !important; }
  #shopify-section-{{ section.id }} .cs-faq-item { background: #FFFFFF !important; border: 1px solid #E2E8F0 !important; box-shadow: 0 2px 8px rgba(15, 23, 42, 0.04) !important; }
  #shopify-section-{{ section.id }} .cs-faq-question { color: #0F172A !important; }
  #shopify-section-{{ section.id }} .cs-faq-answer { color: #475569 !important; }
"""
    }
}

for sec_name, data in section_defaults.items():
    paths = [
        f"shopify-theme/sections/{sec_name}",
        f"sections/{sec_name}"
    ]
    for p in paths:
        if not os.path.exists(p):
            continue
        with open(p, "r", encoding="utf-8") as f:
            content = f.read()

        # Check if custom block is already there
        if "/* DEFAULT WHITE FRANJA STYLES */" in content:
            # remove old default block if needed
            content = re.sub(r'/\* DEFAULT WHITE FRANJA STYLES \*/.*?/\* END DEFAULT WHITE FRANJA STYLES \*/\n?', '', content, flags=re.DOTALL)

        custom_block = f"""/* DEFAULT WHITE FRANJA STYLES */
{data['custom']}
/* END DEFAULT WHITE FRANJA STYLES */
"""
        # Inject at beginning of first {%- style -%} block
        if "{%- style -%}" in content:
            content = content.replace("{%- style -%}", "{%- style -%}\n" + custom_block, 1)
        else:
            content = f"{{%- style -%}}\n{custom_block}{{%- endstyle -%}}\n" + content

        with open(p, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"Updated section: {p}")

print("ALL SECTIONS AND CSS UPDATED SUCCESSFULLY!")

