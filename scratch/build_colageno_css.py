css_content = '''/* ============================================================
   LANDING PAGE COLÁGENO MARINO - LUXURY OCEAN NOIR EDITION
   World TV Colombia - Alta Conversión y Rendimiento Móvil
============================================================ */

:root {
  --cm-bg: #081214;
  --cm-bg-alt: #0C1A1D;
  --cm-card-bg: rgba(255, 255, 255, 0.035);
  --cm-card-border: rgba(0, 229, 255, 0.20);
  --cm-card-hover-border: rgba(0, 229, 255, 0.50);
  --cm-cyan: #00E5FF;
  --cm-teal: #06B6D4;
  --cm-gold: #FBBF24;
  --cm-amber: #F59E0B;
  --cm-text-light: #FFFFFF;
  --cm-text-muted: #94A3B8;
  --cm-glow: rgba(0, 229, 255, 0.35);
}

body.is-landing-colageno {
  background-color: var(--cm-bg) !important;
  color: var(--cm-text-light) !important;
  font-family: 'Assistant', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif !important;
  margin: 0 !important;
  padding: 0 !important;
  padding-top: 0 !important;
  overflow-x: hidden;
}

body.is-landing-colageno .site-header,
body.is-landing-colageno .announcement-bar,
body.is-landing-colageno .site-footer,
body.is-landing-colageno #shopify-section-header,
body.is-landing-colageno #shopify-section-footer,
body.is-landing-colageno .footer,
body.is-landing-colageno footer,
body.is-landing-colageno #headerWrapper {
  display: none !important;
}

body.is-landing-colageno h1,
body.is-landing-colageno h2,
body.is-landing-colageno h3,
body.is-landing-colageno h4 {
  font-family: 'Arsenal', serif !important;
  letter-spacing: -0.02em;
}

.cm-colageno-section {
  position: relative;
  box-sizing: border-box;
}

.cm-section-container {
  max-width: 1200px;
  margin: 0 auto;
  padding: 60px 20px;
}

.cm-section-container.small {
  max-width: 820px;
}

.cm-section-header {
  text-align: center;
  max-width: 760px;
  margin: 0 auto 40px;
}

.cm-section-badge {
  display: inline-block;
  background: rgba(0, 229, 255, 0.10);
  border: 1px solid var(--cm-cyan);
  color: var(--cm-cyan);
  font-size: 11px;
  font-weight: 800;
  text-transform: uppercase;
  letter-spacing: 0.12em;
  padding: 6px 16px;
  border-radius: 999px;
  margin-bottom: 14px;
}

.cm-section-title {
  font-size: clamp(26px, 4vw, 38px);
  font-weight: 700;
  line-height: 1.2;
  margin: 0 0 16px;
  color: var(--cm-text-light);
}

.cm-section-lead {
  font-size: clamp(15px, 2vw, 17px);
  line-height: 1.6;
  color: var(--cm-text-muted);
  margin: 0;
}

/* 1. TICKER SUPERIOR */
.cm-marquee-strip {
  background: #050C0E;
  border-bottom: 1px solid rgba(0, 229, 255, 0.20);
  overflow: hidden;
  white-space: nowrap;
  padding: 8px 0;
}

.cm-marquee-track {
  display: inline-flex;
  animation: cmMarqueeScroll 25s linear infinite;
}

.cm-marquee-item {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  margin-right: 40px;
  font-size: 11px;
  font-weight: 700;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: #CFFAFE;
}

@keyframes cmMarqueeScroll {
  0% { transform: translateX(0); }
  100% { transform: translateX(-50%); }
}

/* NAVEGACIÓN LANDING */
.cm-landing-nav {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 12px 24px;
  background: rgba(8, 18, 20, 0.95);
  backdrop-filter: blur(12px);
  border-bottom: 1px solid rgba(255, 255, 255, 0.06);
  position: sticky;
  top: 0;
  z-index: 100;
}

.cm-nav-logo img {
  height: 38px;
  width: auto;
  display: block;
}

.cm-nav-trust-pill {
  display: flex;
  align-items: center;
  gap: 8px;
  background: rgba(0, 229, 255, 0.10);
  border: 1px solid rgba(0, 229, 255, 0.30);
  color: #CFFAFE;
  font-size: 12px;
  font-weight: 600;
  padding: 6px 14px;
  border-radius: 999px;
}

.cm-nav-cta-btn {
  background: linear-gradient(135deg, #FBBF24 0%, #F59E0B 100%);
  color: #081214;
  font-size: 12px;
  font-weight: 800;
  letter-spacing: 0.05em;
  text-transform: uppercase;
  border: none;
  padding: 10px 18px;
  border-radius: 8px;
  cursor: pointer;
  box-shadow: 0 4px 14px rgba(245, 158, 11, 0.35);
  transition: all 0.2s ease;
}

.cm-nav-cta-btn:hover {
  transform: translateY(-1px);
  box-shadow: 0 6px 18px rgba(245, 158, 11, 0.50);
}

/* 2. HERO PRINCIPAL */
.cm-hero-section {
  padding: 40px 20px 60px;
  background: radial-gradient(circle at 50% 30%, rgba(0, 229, 255, 0.15) 0%, rgba(8, 18, 20, 0) 70%), var(--cm-bg);
}

.cm-hero-grid {
  max-width: 1200px;
  margin: 0 auto;
  display: grid;
  grid-template-columns: 1fr 1.15fr;
  gap: 40px;
  align-items: center;
}

.cm-hero-visual {
  position: relative;
  display: flex;
  justify-content: center;
  align-items: center;
}

.cm-visual-glow {
  position: absolute;
  width: 320px;
  height: 320px;
  background: radial-gradient(circle, rgba(0, 229, 255, 0.35) 0%, rgba(245, 158, 11, 0.15) 50%, transparent 70%);
  filter: blur(40px);
  z-index: 1;
}

.cm-main-product-img {
  position: relative;
  z-index: 2;
  max-width: 200px;
  max-height: 420px;
  width: auto;
  height: auto;
  object-fit: contain;
  filter: drop-shadow(0 18px 36px rgba(0, 229, 255, 0.45));
  transition: transform 0.3s ease;
}

.cm-badge-floating {
  position: absolute;
  z-index: 3;
  display: inline-flex;
  align-items: center;
  gap: 6px;
  background: rgba(8, 18, 20, 0.85);
  backdrop-filter: blur(8px);
  border: 1px solid rgba(0, 229, 255, 0.35);
  color: #FFFFFF;
  font-size: 11px;
  font-weight: 700;
  padding: 6px 12px;
  border-radius: 999px;
  box-shadow: 0 8px 18px rgba(0, 0, 0, 0.5);
}

.cm-badge-floating.top-left { top: 12px; left: 10px; }
.cm-badge-floating.bottom-right { bottom: 12px; right: 10px; }

.cm-hero-copy {
  display: flex;
  flex-direction: column;
  gap: 18px;
}

.cm-rating-pill {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  background: rgba(255, 255, 255, 0.05);
  border: 1px solid rgba(255, 255, 255, 0.1);
  padding: 6px 14px;
  border-radius: 999px;
  width: fit-content;
}

.cm-stars { color: #FBBF24; font-size: 13px; letter-spacing: 2px; }
.cm-rating-text { font-size: 12px; color: var(--cm-text-muted); font-weight: 600; }
.cm-tag-verified {
  background: rgba(0, 229, 255, 0.18);
  color: #67E8F9;
  font-size: 9px;
  font-weight: 800;
  padding: 2px 6px;
  border-radius: 4px;
}

.cm-hero-headline {
  font-size: clamp(28px, 4.2vw, 44px);
  font-weight: 800;
  line-height: 1.15;
  margin: 0;
  color: #FFFFFF;
}

.cm-hero-headline span.cm-accent-cyan {
  color: #00E5FF;
  background: linear-gradient(135deg, #67E8F9 0%, #00E5FF 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
}

.cm-hero-subheadline {
  font-size: clamp(15px, 2vw, 17px);
  line-height: 1.6;
  color: #CBD5E1;
  margin: 0;
}

/* PRICE BOX */
.cm-hero-price-box {
  background: rgba(12, 26, 29, 0.65);
  border: 1px solid rgba(0, 229, 255, 0.25);
  border-radius: 16px;
  padding: 22px;
  display: flex;
  flex-direction: column;
  gap: 14px;
  box-shadow: 0 12px 30px rgba(0, 0, 0, 0.4);
}

.cm-price-row {
  display: flex;
  align-items: center;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 10px;
}

.cm-price-main {
  display: flex;
  align-items: baseline;
  gap: 8px;
}

.cm-price-current {
  font-size: 32px;
  font-weight: 800;
  color: #00E5FF;
}

.cm-price-currency { font-size: 14px; font-weight: 700; color: #94A3B8; }
.cm-price-old { font-size: 16px; color: #64748B; text-decoration: line-through; }

.cm-discount-pill {
  background: rgba(0, 229, 255, 0.15);
  border: 1px solid #00E5FF;
  color: #67E8F9;
  font-size: 11px;
  font-weight: 800;
  padding: 4px 10px;
  border-radius: 6px;
}

.cm-shipping-note {
  display: flex;
  gap: 16px;
  font-size: 12px;
  font-weight: 600;
  color: #A5F3FC;
}

.cm-btn-cta-master {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 10px;
  background: linear-gradient(135deg, #FBBF24 0%, #F59E0B 100%);
  color: #081214;
  font-size: 16px;
  font-weight: 800;
  letter-spacing: 0.04em;
  padding: 16px 28px;
  border: none;
  border-radius: 10px;
  cursor: pointer;
  box-shadow: 0 8px 24px rgba(245, 158, 11, 0.40);
  transition: all 0.2s ease;
  width: 100%;
}

.cm-btn-cta-master:hover {
  transform: translateY(-2px);
  box-shadow: 0 12px 30px rgba(245, 158, 11, 0.55);
}

/* 3. TRUST BAR */
.cm-trust-bar-section {
  background: rgba(12, 26, 29, 0.45);
  border-top: 1px solid rgba(255, 255, 255, 0.05);
  border-bottom: 1px solid rgba(255, 255, 255, 0.05);
  padding: 24px 20px;
}

.cm-trust-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 20px;
}

.cm-trust-card {
  display: flex;
  align-items: center;
  gap: 14px;
}

.cm-trust-icon-box {
  width: 44px;
  height: 44px;
  border-radius: 10px;
  background: rgba(255, 255, 255, 0.05);
  border: 1px solid rgba(255, 255, 255, 0.1);
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}

.cm-trust-text h4 {
  font-size: 14px;
  font-weight: 700;
  margin: 0 0 2px;
  color: #FFFFFF;
}

.cm-trust-text p {
  font-size: 12px;
  color: var(--cm-text-muted);
  margin: 0;
}

/* 4. BENEFICIOS GRID */
.cm-benefits-section {
  background: var(--cm-bg-alt);
}

.cm-benefits-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 24px;
}

.cm-benefit-card {
  background: rgba(255, 255, 255, 0.03);
  border: 1px solid var(--cm-card-border);
  border-radius: 16px;
  padding: 28px;
  transition: all 0.25s ease;
}

.cm-benefit-card:hover {
  transform: translateY(-4px);
  border-color: var(--cm-card-hover-border);
  background: rgba(0, 229, 255, 0.06);
}

.cm-b-icon {
  width: 48px;
  height: 48px;
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  margin-bottom: 18px;
}

.cm-b-icon.cyan { background: rgba(0, 229, 255, 0.15); border: 1px solid rgba(0, 229, 255, 0.3); }
.cm-b-icon.amber { background: rgba(245, 158, 11, 0.15); border: 1px solid rgba(245, 158, 11, 0.3); }
.cm-b-icon.teal { background: rgba(6, 182, 212, 0.15); border: 1px solid rgba(6, 182, 212, 0.3); }
.cm-b-icon.gold { background: rgba(251, 191, 36, 0.15); border: 1px solid rgba(251, 191, 36, 0.3); }
.cm-b-icon.green { background: rgba(52, 211, 153, 0.15); border: 1px solid rgba(52, 211, 153, 0.3); }
.cm-b-icon.ocean { background: rgba(56, 189, 248, 0.15); border: 1px solid rgba(56, 189, 248, 0.3); }

.cm-benefit-card h3 {
  font-size: 18px;
  font-weight: 700;
  margin: 0 0 10px;
  color: #FFFFFF;
}

.cm-benefit-card p {
  font-size: 14px;
  line-height: 1.6;
  color: var(--cm-text-muted);
  margin: 0;
}

/* 5. INGREDIENTES */
.cm-ingredients-section {
  background: var(--cm-bg);
}

.cm-ing-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 20px;
  margin-bottom: 40px;
}

.cm-ing-card {
  background: rgba(12, 26, 29, 0.5);
  border: 1px solid rgba(0, 229, 255, 0.2);
  border-radius: 14px;
  padding: 24px;
  position: relative;
  text-align: center;
}

.cm-ing-icon-img {
  width: 56px;
  height: 56px;
  object-fit: contain;
  margin: 0 auto 12px;
  display: block;
}

.cm-ing-badge {
  font-size: 10px;
  font-weight: 800;
  text-transform: uppercase;
  color: #00E5FF;
  letter-spacing: 0.08em;
  margin-bottom: 8px;
}

.cm-ing-card h3 {
  font-size: 17px;
  font-weight: 700;
  color: #FFFFFF;
  margin: 0 0 10px;
}

.cm-ing-card p {
  font-size: 13px;
  line-height: 1.55;
  color: #CBD5E1;
  margin: 0;
}

.cm-usage-banner {
  display: grid;
  grid-template-columns: 1.2fr 1fr;
  gap: 24px;
  align-items: center;
  background: rgba(12, 26, 29, 0.6);
  border: 1px solid rgba(0, 229, 255, 0.2);
  border-radius: 20px;
  padding: 32px;
}

.cm-usage-card h3 { font-size: 22px; font-weight: 800; color: #FFFFFF; margin: 10px 0 16px; }

.cm-usage-list {
  list-style: none;
  padding: 0;
  margin: 0;
  display: flex;
  flex-direction: column;
  gap: 12px;
  font-size: 14px;
  color: #CBD5E1;
}

.cm-usage-list strong { color: #00E5FF; }

.cm-usage-visual img {
  width: 100%;
  height: 280px;
  object-fit: cover;
  border-radius: 16px;
  display: block;
}

/* 6. TABLA DE PAQUETES (BUNDLES) */
.cm-pricing-section {
  background: var(--cm-bg-alt);
}

.cm-bundles-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 24px;
  align-items: stretch;
}

.cm-bundle-card {
  background: rgba(255, 255, 255, 0.03);
  border: 1px solid rgba(255, 255, 255, 0.1);
  border-radius: 20px;
  padding: 32px 24px;
  display: flex;
  flex-direction: column;
  align-items: center;
  text-align: center;
  position: relative;
  cursor: pointer;
  transition: all 0.25s ease;
}

.cm-bundle-card:hover {
  transform: translateY(-4px);
  border-color: rgba(0, 229, 255, 0.4);
}

.cm-bundle-card.featured {
  background: linear-gradient(180deg, rgba(0, 229, 255, 0.12) 0%, rgba(8, 18, 20, 0.8) 100%);
  border: 2px solid #FBBF24;
  box-shadow: 0 16px 40px rgba(251, 191, 36, 0.15);
  transform: scale(1.03);
}

.cm-bundle-card.featured:hover {
  transform: scale(1.03) translateY(-4px);
}

.cm-bundle-ribbon {
  position: absolute;
  top: -14px;
  background: linear-gradient(135deg, #FBBF24 0%, #F59E0B 100%);
  color: #081214;
  font-size: 11px;
  font-weight: 800;
  letter-spacing: 0.08em;
  padding: 5px 16px;
  border-radius: 999px;
  box-shadow: 0 4px 12px rgba(245, 158, 11, 0.4);
}

.cm-bundle-badge-top {
  position: absolute;
  top: -12px;
  background: #00E5FF;
  color: #081214;
  font-size: 11px;
  font-weight: 800;
  letter-spacing: 0.08em;
  padding: 4px 14px;
  border-radius: 999px;
}

.cm-bundle-top h3 { font-size: 22px; font-weight: 700; margin: 0 0 4px; color: #FFFFFF; }
.cm-bundle-subtitle { font-size: 13px; color: var(--cm-text-muted); margin: 0 0 16px; }

.cm-bundle-img {
  width: 140px;
  height: 140px;
  object-fit: contain;
  margin: 12px 0 16px;
  filter: drop-shadow(0 8px 16px rgba(0, 0, 0, 0.5));
}

.cm-bundle-pricing {
  margin-bottom: 20px;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 4px;
}

.cm-b-old { font-size: 14px; color: #64748B; text-decoration: line-through; }
.cm-b-current { font-size: 28px; font-weight: 800; color: #FFFFFF; }
.cm-b-current small { font-size: 14px; color: #94A3B8; }
.cm-b-unit { font-size: 12px; color: #FBBF24; font-weight: 700; }

.cm-b-tag {
  font-size: 10px;
  font-weight: 800;
  padding: 3px 10px;
  border-radius: 4px;
  letter-spacing: 0.05em;
  margin-top: 4px;
}

.cm-b-tag.green { background: rgba(52, 211, 153, 0.15); color: #34D399; }
.cm-b-tag.gold { background: rgba(251, 191, 36, 0.15); color: #FBBF24; border: 1px solid rgba(251, 191, 36, 0.3); }
.cm-b-tag.cyan { background: rgba(0, 229, 255, 0.15); color: #67E8F9; border: 1px solid rgba(0, 229, 255, 0.3); }

.cm-bundle-perks {
  list-style: none;
  padding: 0;
  margin: 0 0 24px;
  font-size: 13px;
  color: #CBD5E1;
  display: flex;
  flex-direction: column;
  gap: 8px;
  text-align: left;
  width: 100%;
}

.cm-bundle-perks li { display: flex; align-items: center; gap: 8px; }

.cm-bundle-btn {
  width: 100%;
  padding: 13px;
  border-radius: 10px;
  font-size: 13px;
  font-weight: 800;
  letter-spacing: 0.05em;
  border: none;
  cursor: pointer;
  transition: all 0.2s ease;
}

.cm-bundle-btn.primary {
  background: linear-gradient(135deg, #FBBF24 0%, #F59E0B 100%);
  color: #081214;
  box-shadow: 0 6px 18px rgba(245, 158, 11, 0.35);
}

.cm-bundle-btn.secondary {
  background: rgba(255, 255, 255, 0.08);
  color: #FFFFFF;
}

.cm-bundle-btn.secondary:hover {
  background: rgba(255, 255, 255, 0.15);
}

/* 7. PASOS */
.cm-steps-section {
  background: var(--cm-bg);
}

.cm-steps-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 24px;
}

.cm-step-card {
  background: rgba(12, 26, 29, 0.4);
  border: 1px solid rgba(0, 229, 255, 0.2);
  border-radius: 16px;
  padding: 30px 24px;
  text-align: center;
}

.cm-step-num {
  width: 44px;
  height: 44px;
  background: linear-gradient(135deg, #00E5FF 0%, #06B6D4 100%);
  color: #081214;
  font-size: 18px;
  font-weight: 800;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  margin: 0 auto 16px;
}

.cm-step-card h3 { font-size: 18px; font-weight: 700; margin: 0 0 10px; color: #FFFFFF; }
.cm-step-card p { font-size: 13px; line-height: 1.6; color: var(--cm-text-muted); margin: 0; }

/* 8. FORMULARIO DIRECTO */
.cm-order-form-section {
  background: var(--cm-bg-alt);
}

.cm-order-card {
  background: rgba(8, 18, 20, 0.85);
  border: 1px solid rgba(0, 229, 255, 0.3);
  border-radius: 20px;
  padding: 32px;
  box-shadow: 0 16px 40px rgba(0, 0, 0, 0.5);
}

.cm-form-packages-block {
  margin-bottom: 24px;
}

.cm-form-label {
  display: block;
  font-size: 13px;
  font-weight: 700;
  color: #CBD5E1;
  margin-bottom: 10px;
  text-transform: uppercase;
  letter-spacing: 0.05em;
}

.cm-modal-packages {
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.cm-modal-pkg-item {
  display: flex;
  align-items: center;
  justify-content: space-between;
  background: rgba(255, 255, 255, 0.03);
  border: 1px solid rgba(255, 255, 255, 0.1);
  border-radius: 12px;
  padding: 12px 16px;
  cursor: pointer;
  transition: all 0.2s ease;
}

.cm-modal-pkg-item.active {
  background: rgba(0, 229, 255, 0.12);
  border-color: #00E5FF;
}

.cm-modal-pkg-item input { margin-right: 12px; accent-color: #00E5FF; }

.cm-modal-pkg-info strong {
  display: block;
  font-size: 14px;
  color: #FFFFFF;
}

.cm-modal-pkg-info span {
  font-size: 12px;
  color: #94A3B8;
}

.cm-modal-pkg-price {
  font-size: 16px;
  font-weight: 800;
  color: #00E5FF;
}

.cm-form-group {
  margin-bottom: 16px;
}

.cm-form-group label {
  display: block;
  font-size: 12px;
  font-weight: 600;
  color: #E2E8F0;
  margin-bottom: 6px;
}

.cm-form-group input,
.cm-form-group select {
  width: 100%;
  background: rgba(0, 0, 0, 0.35);
  border: 1px solid rgba(255, 255, 255, 0.15);
  border-radius: 10px;
  padding: 12px 14px;
  color: #FFFFFF;
  font-size: 14px;
  box-sizing: border-box;
}

.cm-form-group input:focus,
.cm-form-group select:focus {
  outline: none;
  border-color: #00E5FF;
}

.cm-form-row {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 16px;
}

.cm-order-summary {
  background: rgba(0, 229, 255, 0.08);
  border: 1px dashed rgba(0, 229, 255, 0.3);
  border-radius: 12px;
  padding: 16px;
  margin: 20px 0;
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.cm-sum-row {
  display: flex;
  justify-content: space-between;
  font-size: 13px;
  color: #CBD5E1;
}

.cm-sum-row.total {
  border-top: 1px solid rgba(255, 255, 255, 0.1);
  padding-top: 8px;
  margin-top: 4px;
  font-size: 16px;
  font-weight: 800;
  color: #FFFFFF;
}

.cm-sum-row.total strong { color: #00E5FF; }
.cm-free-shipping { color: #34D399; }

.cm-form-submit-btn {
  width: 100%;
  background: linear-gradient(135deg, #FBBF24 0%, #F59E0B 100%);
  color: #081214;
  font-size: 16px;
  font-weight: 800;
  letter-spacing: 0.05em;
  padding: 16px;
  border: none;
  border-radius: 12px;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 10px;
  box-shadow: 0 8px 24px rgba(245, 158, 11, 0.4);
  transition: all 0.2s ease;
}

.cm-form-submit-btn:hover {
  transform: translateY(-2px);
  box-shadow: 0 12px 30px rgba(245, 158, 11, 0.55);
}

.cm-form-security-note {
  text-align: center;
  font-size: 11px;
  color: #94A3B8;
  margin: 14px 0 0;
}

/* 9. REVIEWS */
.cm-reviews-section {
  background: var(--cm-bg);
}

.cm-reviews-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 24px;
}

.cm-review-card {
  background: rgba(12, 26, 29, 0.4);
  border: 1px solid rgba(0, 229, 255, 0.2);
  border-radius: 16px;
  padding: 24px;
}

.cm-rev-top {
  display: flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 12px;
  position: relative;
}

.cm-rev-avatar {
  width: 38px;
  height: 38px;
  border-radius: 50%;
  background: linear-gradient(135deg, #00E5FF 0%, #06B6D4 100%);
  color: #081214;
  font-size: 13px;
  font-weight: 800;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}

.cm-rev-top h4 { font-size: 14px; font-weight: 700; margin: 0; color: #FFFFFF; }
.cm-rev-city { font-size: 11px; color: #94A3B8; }
.cm-verified-badge {
  margin-left: auto;
  font-size: 10px;
  font-weight: 700;
  color: #00E5FF;
  background: rgba(0, 229, 255, 0.15);
  padding: 2px 6px;
  border-radius: 4px;
}

.cm-rev-stars { color: #FBBF24; font-size: 13px; margin-bottom: 10px; letter-spacing: 2px; }
.cm-rev-text { font-size: 13px; line-height: 1.6; color: #CBD5E1; margin: 0; }

/* 10. FAQ */
.cm-faq-section {
  background: var(--cm-bg-alt);
}

.cm-faq-list {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.cm-faq-item {
  background: rgba(12, 26, 29, 0.4);
  border: 1px solid rgba(0, 229, 255, 0.2);
  border-radius: 12px;
  overflow: hidden;
}

.cm-faq-item summary {
  padding: 16px 20px;
  font-size: 15px;
  font-weight: 700;
  color: #FFFFFF;
  cursor: pointer;
  list-style: none;
  display: flex;
  align-items: center;
  justify-content: space-between;
}

.cm-faq-item summary::-webkit-details-marker { display: none; }
.cm-faq-item summary::after {
  content: "+";
  font-size: 20px;
  font-weight: 400;
  color: #00E5FF;
}

.cm-faq-item[open] summary::after {
  content: "−";
}

.cm-faq-answer {
  padding: 0 20px 18px;
  font-size: 14px;
  line-height: 1.6;
  color: #CBD5E1;
}

.cm-faq-answer p { margin: 0; }

/* 11. MODAL DE PEDIDO RÁPIDO */
.cm-order-modal-overlay {
  position: fixed;
  inset: 0;
  background: rgba(0, 0, 0, 0.75);
  backdrop-filter: blur(8px);
  z-index: 1000;
  display: none;
  align-items: center;
  justify-content: center;
  padding: 20px;
}

.cm-order-modal-overlay.open {
  display: flex;
}

.cm-modal-container {
  background: #081214;
  border: 1px solid rgba(0, 229, 255, 0.35);
  border-radius: 20px;
  max-width: 520px;
  width: 100%;
  max-height: 90vh;
  overflow-y: auto;
  padding: 28px;
  position: relative;
  box-shadow: 0 20px 50px rgba(0, 0, 0, 0.7);
}

.cm-modal-close-btn {
  position: absolute;
  top: 14px;
  right: 16px;
  background: none;
  border: none;
  color: #94A3B8;
  font-size: 24px;
  cursor: pointer;
}

.cm-modal-header {
  text-align: center;
  margin-bottom: 20px;
}

.cm-modal-header h3 {
  font-size: 20px;
  font-weight: 800;
  margin: 8px 0 4px;
  color: #FFFFFF;
}

.cm-modal-header p {
  font-size: 12px;
  color: #94A3B8;
  margin: 0;
}

/* 12. BARRA FLOTANTE MÓVIL */
.cm-sticky-bottom-bar {
  position: fixed;
  bottom: 0;
  left: 0;
  right: 0;
  background: rgba(8, 18, 20, 0.95);
  backdrop-filter: blur(12px);
  border-top: 1px solid rgba(0, 229, 255, 0.25);
  padding: 10px 16px;
  z-index: 99;
  display: none;
}

.cm-sticky-content {
  display: flex;
  align-items: center;
  justify-content: space-between;
  max-width: 600px;
  margin: 0 auto;
}

.cm-sticky-info {
  display: flex;
  flex-direction: column;
}

.cm-sticky-label { font-size: 11px; color: #94A3B8; }
.cm-sticky-price { font-size: 16px; font-weight: 800; color: #00E5FF; }

.cm-sticky-btn {
  display: flex;
  align-items: center;
  gap: 6px;
  background: linear-gradient(135deg, #FBBF24 0%, #F59E0B 100%);
  color: #081214;
  font-size: 13px;
  font-weight: 800;
  padding: 10px 18px;
  border-radius: 8px;
  border: none;
  cursor: pointer;
  box-shadow: 0 4px 12px rgba(245, 158, 11, 0.4);
}

/* ============================================================
   RESPONSIVIDAD Y OPTIMIZACIÓN MÓVIL EXACTA (0 DEAD SPACE)
============================================================ */
@media (max-width: 992px) {
  .cm-hero-grid { grid-template-columns: 1fr; gap: 24px; text-align: center; }
  .cm-hero-copy { align-items: center; }
  .cm-rating-pill { margin: 0 auto; }
  .cm-trust-grid { grid-template-columns: repeat(2, 1fr); }
  .cm-benefits-grid { grid-template-columns: 1fr; }
  .cm-ing-grid { grid-template-columns: 1fr; }
  .cm-usage-banner { grid-template-columns: 1fr; }
  .cm-bundles-grid { grid-template-columns: 1fr; }
  .cm-bundle-card.featured { transform: none; }
  .cm-bundle-card.featured:hover { transform: translateY(-4px); }
  .cm-steps-grid { grid-template-columns: 1fr; }
  .cm-reviews-grid { grid-template-columns: 1fr; }
}

@media (max-width: 600px) {
  .cm-landing-nav { padding: 10px 14px; }
  .cm-nav-trust-pill { display: none; }
  .cm-nav-cta-btn { padding: 8px 12px; font-size: 11px; }

  /* CERO ESPACIO MUERTO EN HERO MÓVIL */
  .cm-hero-section {
    min-height: auto !important;
    padding: 6px 14px 20px !important;
  }

  .cm-hero-visual {
    margin-bottom: 2px !important;
  }

  .cm-main-product-img {
    max-width: 130px !important;
    max-height: 220px !important;
    width: auto !important;
    height: auto !important;
    object-fit: contain !important;
    filter: drop-shadow(0 14px 28px rgba(0, 229, 255, 0.45)) !important;
  }

  .cm-visual-glow {
    width: 200px;
    height: 200px;
  }

  .cm-badge-floating {
    font-size: 10px;
    padding: 4px 8px;
  }

  .cm-hero-headline {
    font-size: 24px;
    line-height: 1.2;
  }

  .cm-hero-subheadline {
    font-size: 14px;
    line-height: 1.5;
  }

  .cm-hero-price-box {
    padding: 16px;
    width: 100%;
    box-sizing: border-box;
  }

  .cm-price-current { font-size: 26px; }

  .cm-trust-grid { grid-template-columns: 1fr; }
  .cm-form-row { grid-template-columns: 1fr; }
  .cm-order-card { padding: 20px 16px; }

  .cm-sticky-bottom-bar {
    display: block;
  }

  body.is-landing-colageno {
    padding-bottom: 70px !important;
  }
}
'''

with open("shopify-theme/assets/landing-colageno-marino.css", "w", encoding="utf-8") as f:
    f.write(css_content.strip() + "\n")

print("Created shopify-theme/assets/landing-colageno-marino.css successfully!")
