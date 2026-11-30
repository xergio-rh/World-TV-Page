# Clean up res-credentials.liquid, res-faq.liquid, and res-reviews.liquid

# 1. res-credentials.liquid
res_cred_html = """{%- style -%}
  {% if section.settings.bg_color != blank %}
    #shopify-section-{{ section.id }} .res-trust-bar-section { background: {{ section.settings.bg_color }} !important; }
  {% endif %}
  {% if section.settings.card_bg != blank %}
    #shopify-section-{{ section.id }} .res-trust-badge-card { background: {{ section.settings.card_bg }} !important; }
  {% endif %}
  {% if section.settings.card_border != blank %}
    #shopify-section-{{ section.id }} .res-trust-badge-card { border-color: {{ section.settings.card_border }} !important; }
  {% endif %}
  {% if section.settings.title_color != blank %}
    #shopify-section-{{ section.id }} .res-trust-badge-info strong { color: {{ section.settings.title_color }} !important; }
  {% endif %}
  {% if section.settings.desc_color != blank %}
    #shopify-section-{{ section.id }} .res-trust-badge-info span { color: {{ section.settings.desc_color }} !important; }
  {% endif %}
{%- endstyle -%}

<!-- 3. BARRA DE CONFIANZA Y CERTIFICACIONES -->
<section class="res-trust-bar-section res-resveratrol-section" {{ section.shopify_attributes }}>
  <div class="res-trust-bar-grid">
    {% if section.settings.trust1_title != blank %}
      <div class="res-trust-badge-card">
        <div class="res-trust-badge-icon">
          <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#F7C948" stroke-width="2"><circle cx="12" cy="12" r="10"></circle><polyline points="12 6 12 12 16 14"></polyline></svg>
        </div>
        <div class="res-trust-badge-info">
          <strong>{{ section.settings.trust1_title }}</strong>
          {% if section.settings.trust1_desc != blank %}
            <span>{{ section.settings.trust1_desc }}</span>
          {% endif %}
        </div>
      </div>
    {% endif %}

    {% if section.settings.trust2_title != blank %}
      <div class="res-trust-badge-card">
        <div class="res-trust-badge-icon">
          <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#34D399" stroke-width="2"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path><path d="m9 12 2 2 4-4"></path></svg>
        </div>
        <div class="res-trust-badge-info">
          <strong>{{ section.settings.trust2_title }}</strong>
          {% if section.settings.trust2_desc != blank %}
            <span>{{ section.settings.trust2_desc }}</span>
          {% endif %}
        </div>
      </div>
    {% endif %}

    {% if section.settings.trust3_title != blank %}
      <div class="res-trust-badge-card">
        <div class="res-trust-badge-icon">
          <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#F7C948" stroke-width="2"><rect x="1" y="3" width="15" height="13"></rect><polygon points="16 8 20 8 23 11 23 16 16 16 8"></polygon><circle cx="5.5" cy="18.5" r="2.5"></circle><circle cx="18.5" cy="18.5" r="2.5"></circle></svg>
        </div>
        <div class="res-trust-badge-info">
          <strong>{{ section.settings.trust3_title }}</strong>
          {% if section.settings.trust3_desc != blank %}
            <span>{{ section.settings.trust3_desc }}</span>
          {% endif %}
        </div>
      </div>
    {% endif %}

    {% if section.settings.trust4_title != blank %}
      <div class="res-trust-badge-card">
        <div class="res-trust-badge-icon">
          <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#34D399" stroke-width="2"><rect x="2" y="4" width="20" height="16" rx="2"></rect><circle cx="12" cy="12" r="3"></circle><line x1="6" y1="12" x2="6" y2="12"></line><line x1="18" y1="12" x2="18" y2="12"></line></svg>
        </div>
        <div class="res-trust-badge-info">
          <strong>{{ section.settings.trust4_title }}</strong>
          {% if section.settings.trust4_desc != blank %}
            <span>{{ section.settings.trust4_desc }}</span>
          {% endif %}
        </div>
      </div>
    {% endif %}
  </div>
</section>
"""

with open('shopify-theme/sections/res-credentials.liquid') as f:
    orig = f.read()
schema_idx = orig.find('{% schema %}')
with open('shopify-theme/sections/res-credentials.liquid', 'w') as f:
    f.write(res_cred_html + '\n' + orig[schema_idx:])
print('Fixed res-credentials.liquid')

# 2. res-faq.liquid
res_faq_html = """{%- style -%}
  {% if section.settings.bg_color != blank %}
    #shopify-section-{{ section.id }} .res-faq-section { background: {{ section.settings.bg_color }} !important; }
  {% endif %}
  {% if section.settings.card_bg != blank %}
    #shopify-section-{{ section.id }} .res-faq-item { background: {{ section.settings.card_bg }} !important; }
  {% endif %}
  {% if section.settings.card_border != blank %}
    #shopify-section-{{ section.id }} .res-faq-item { border-color: {{ section.settings.card_border }} !important; }
  {% endif %}
  {% if section.settings.q_color != blank %}
    #shopify-section-{{ section.id }} .res-faq-question span { color: {{ section.settings.q_color }} !important; }
  {% endif %}
  {% if section.settings.a_color != blank %}
    #shopify-section-{{ section.id }} .res-faq-answer { color: {{ section.settings.a_color }} !important; }
  {% endif %}
{%- endstyle -%}

<!-- 9. PREGUNTAS FRECUENTES -->
<section class="res-faq-section res-resveratrol-section" {{ section.shopify_attributes }}>
  <div class="res-section-header">
    {% if section.settings.badge != blank %}
      <div class="res-section-badge">{{ section.settings.badge }}</div>
    {% endif %}
    {% if section.settings.title != blank %}
      <h2 class="res-section-title">{{ section.settings.title }}</h2>
    {% endif %}
  </div>

  <div class="res-faq-container">
    {% if section.settings.faq1_q != blank %}
      <div class="res-faq-item active">
        <div class="res-faq-question" onclick="toggleResveratrolFaq(this)">
          <span>{{ section.settings.faq1_q }}</span>
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polyline points="6 9 12 15 18 9"></polyline></svg>
        </div>
        {% if section.settings.faq1_a != blank %}
          <div class="res-faq-answer">
            {{ section.settings.faq1_a }}
          </div>
        {% endif %}
      </div>
    {% endif %}

    {% if section.settings.faq2_q != blank %}
      <div class="res-faq-item">
        <div class="res-faq-question" onclick="toggleResveratrolFaq(this)">
          <span>{{ section.settings.faq2_q }}</span>
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polyline points="6 9 12 15 18 9"></polyline></svg>
        </div>
        {% if section.settings.faq2_a != blank %}
          <div class="res-faq-answer">
            {{ section.settings.faq2_a }}
          </div>
        {% endif %}
      </div>
    {% endif %}

    {% if section.settings.faq3_q != blank %}
      <div class="res-faq-item">
        <div class="res-faq-question" onclick="toggleResveratrolFaq(this)">
          <span>{{ section.settings.faq3_q }}</span>
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polyline points="6 9 12 15 18 9"></polyline></svg>
        </div>
        {% if section.settings.faq3_a != blank %}
          <div class="res-faq-answer">
            {{ section.settings.faq3_a }}
          </div>
        {% endif %}
      </div>
    {% endif %}

    {% if section.settings.faq4_q != blank %}
      <div class="res-faq-item">
        <div class="res-faq-question" onclick="toggleResveratrolFaq(this)">
          <span>{{ section.settings.faq4_q }}</span>
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polyline points="6 9 12 15 18 9"></polyline></svg>
        </div>
        {% if section.settings.faq4_a != blank %}
          <div class="res-faq-answer">
            {{ section.settings.faq4_a }}
          </div>
        {% endif %}
      </div>
    {% endif %}

    {% if section.settings.faq5_q != blank %}
      <div class="res-faq-item">
        <div class="res-faq-question" onclick="toggleResveratrolFaq(this)">
          <span>{{ section.settings.faq5_q }}</span>
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polyline points="6 9 12 15 18 9"></polyline></svg>
        </div>
        {% if section.settings.faq5_a != blank %}
          <div class="res-faq-answer">
            {{ section.settings.faq5_a }}
          </div>
        {% endif %}
      </div>
    {% endif %}
  </div>
</section>
"""

with open('shopify-theme/sections/res-faq.liquid') as f:
    orig = f.read()
schema_idx = orig.find('{% schema %}')
with open('shopify-theme/sections/res-faq.liquid', 'w') as f:
    f.write(res_faq_html + '\n' + orig[schema_idx:])
print('Fixed res-faq.liquid')

# 3. res-reviews.liquid
res_rev_html = """{%- style -%}
  {% if section.settings.bg_color != blank %}
    #shopify-section-{{ section.id }} .res-reviews-section { background: {{ section.settings.bg_color }} !important; }
  {% endif %}
  {% if section.settings.card_bg != blank %}
    #shopify-section-{{ section.id }} .res-review-card { background: {{ section.settings.card_bg }} !important; }
  {% endif %}
  {% if section.settings.card_border != blank %}
    #shopify-section-{{ section.id }} .res-review-card { border-color: {{ section.settings.card_border }} !important; }
  {% endif %}
  {% if section.settings.author_color != blank %}
    #shopify-section-{{ section.id }} .res-review-author { color: {{ section.settings.author_color }} !important; }
  {% endif %}
  {% if section.settings.comment_color != blank %}
    #shopify-section-{{ section.id }} .res-review-comment { color: {{ section.settings.comment_color }} !important; }
  {% endif %}
{%- endstyle -%}

<!-- 8. RESEÑAS Y PRUEBA SOCIAL -->
<section class="res-reviews-section res-resveratrol-section" {{ section.shopify_attributes }}>
  <div class="res-section-header">
    {% if section.settings.badge != blank %}
      <div class="res-section-badge">{{ section.settings.badge }}</div>
    {% endif %}
    {% if section.settings.title != blank %}
      <h2 class="res-section-title">{{ section.settings.title }}</h2>
    {% endif %}
    {% if section.settings.lead != blank %}
      <p class="res-section-lead">{{ section.settings.lead }}</p>
    {% endif %}
  </div>

  <div class="res-reviews-grid">
    <!-- Testimonio 1 -->
    {% if section.settings.r1_author != blank %}
      <div class="res-review-card">
        <div class="res-review-header">
          <div>
            <div class="res-review-author">{{ section.settings.r1_author }}</div>
            {% if section.settings.r1_city != blank %}
              <div class="res-review-location">{{ section.settings.r1_city }}</div>
            {% endif %}
          </div>
          <span class="res-verified-pill">Compra Verificada</span>
        </div>
        <div class="res-stars-svg-row">
          <svg width="13" height="13" viewBox="0 0 24 24" fill="#F7C948"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"></polygon></svg>
          <svg width="13" height="13" viewBox="0 0 24 24" fill="#F7C948"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"></polygon></svg>
          <svg width="13" height="13" viewBox="0 0 24 24" fill="#F7C948"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"></polygon></svg>
          <svg width="13" height="13" viewBox="0 0 24 24" fill="#F7C948"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"></polygon></svg>
          <svg width="13" height="13" viewBox="0 0 24 24" fill="#F7C948"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"></polygon></svg>
        </div>
        {% if section.settings.r1_comment != blank %}
          <p class="res-review-comment">{{ section.settings.r1_comment }}</p>
        {% endif %}
      </div>
    {% endif %}

    <!-- Testimonio 2 -->
    {% if section.settings.r2_author != blank %}
      <div class="res-review-card">
        <div class="res-review-header">
          <div>
            <div class="res-review-author">{{ section.settings.r2_author }}</div>
            {% if section.settings.r2_city != blank %}
              <div class="res-review-location">{{ section.settings.r2_city }}</div>
            {% endif %}
          </div>
          <span class="res-verified-pill">Compra Verificada</span>
        </div>
        <div class="res-stars-svg-row">
          <svg width="13" height="13" viewBox="0 0 24 24" fill="#F7C948"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"></polygon></svg>
          <svg width="13" height="13" viewBox="0 0 24 24" fill="#F7C948"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"></polygon></svg>
          <svg width="13" height="13" viewBox="0 0 24 24" fill="#F7C948"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"></polygon></svg>
          <svg width="13" height="13" viewBox="0 0 24 24" fill="#F7C948"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"></polygon></svg>
          <svg width="13" height="13" viewBox="0 0 24 24" fill="#F7C948"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"></polygon></svg>
        </div>
        {% if section.settings.r2_comment != blank %}
          <p class="res-review-comment">{{ section.settings.r2_comment }}</p>
        {% endif %}
      </div>
    {% endif %}

    <!-- Testimonio 3 -->
    {% if section.settings.r3_author != blank %}
      <div class="res-review-card">
        <div class="res-review-header">
          <div>
            <div class="res-review-author">{{ section.settings.r3_author }}</div>
            {% if section.settings.r3_city != blank %}
              <div class="res-review-location">{{ section.settings.r3_city }}</div>
            {% endif %}
          </div>
          <span class="res-verified-pill">Compra Verificada</span>
        </div>
        <div class="res-stars-svg-row">
          <svg width="13" height="13" viewBox="0 0 24 24" fill="#F7C948"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"></polygon></svg>
          <svg width="13" height="13" viewBox="0 0 24 24" fill="#F7C948"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"></polygon></svg>
          <svg width="13" height="13" viewBox="0 0 24 24" fill="#F7C948"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"></polygon></svg>
          <svg width="13" height="13" viewBox="0 0 24 24" fill="#F7C948"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"></polygon></svg>
          <svg width="13" height="13" viewBox="0 0 24 24" fill="#F7C948"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"></polygon></svg>
        </div>
        {% if section.settings.r3_comment != blank %}
          <p class="res-review-comment">{{ section.settings.r3_comment }}</p>
        {% endif %}
      </div>
    {% endif %}
  </div>
</section>
"""

with open('shopify-theme/sections/res-reviews.liquid') as f:
    orig = f.read()
schema_idx = orig.find('{% schema %}')
with open('shopify-theme/sections/res-reviews.liquid', 'w') as f:
    f.write(res_rev_html + '\n' + orig[schema_idx:])
print('Fixed res-reviews.liquid')

