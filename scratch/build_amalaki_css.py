css_content = '''/* ============================================================
   LANDING PAGE AMALAKI - LUXURY BOTANICAL NOIR EDITION
   World TV Colombia - Alta Conversión y Rendimiento Móvil
============================================================ */

:root {
  --ama-bg: #0B1411;
  --ama-bg-alt: #102019;
  --ama-card-bg: rgba(255, 255, 255, 0.04);
  --ama-card-border: rgba(16, 185, 129, 0.20);
  --ama-card-hover-border: rgba(16, 185, 129, 0.50);
  --ama-emerald: #10B981;
  --ama-green-light: #34D399;
  --ama-ruby: #EF4444;
  --ama-gold: #FBBF24;
  --ama-amber: #F59E0B;
  --ama-text-light: #FFFFFF;
  --ama-text-muted: #9CA3AF;
  --ama-glow: rgba(16, 185, 129, 0.30);
}

body.is-landing-amalaki {
  background-color: var(--ama-bg) !important;
  color: var(--ama-text-light) !important;
  font-family: 'Assistant', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif !important;
  margin: 0 !important;
  padding: 0 !important;
  padding-top: 0 !important;
  overflow-x: hidden;
}

body.is-landing-amalaki .site-header,
body.is-landing-amalaki .announcement-bar,
body.is-landing-amalaki .site-footer,
body.is-landing-amalaki #shopify-section-header,
body.is-landing-amalaki #shopify-section-footer,
body.is-landing-amalaki .footer,
body.is-landing-amalaki footer,
body.is-landing-amalaki #headerWrapper {
  display: none !important;
}

body.is-landing-amalaki h1,
body.is-landing-amalaki h2,
body.is-landing-amalaki h3,
body.is-landing-amalaki h4 {
  font-family: 'Arsenal', serif !important;
  letter-spacing: -0.02em;
}

.ama-amalaki-section {
  position: relative;
  box-sizing: border-box;
}

.ama-section-container {
  max-width: 1200px;
  margin: 0 auto;
  padding: 60px 20px;
}

.ama-section-container.small {
  max-width: 820px;
}

.ama-section-header {
  text-align: center;
  max-width: 760px;
  margin: 0 auto 40px;
}

.ama-section-badge {
  display: inline-block;
  background: rgba(16, 185, 129, 0.12);
  border: 1px solid var(--ama-emerald);
  color: var(--ama-emerald);
  font-size: 11px;
  font-weight: 800;
  text-transform: uppercase;
  letter-spacing: 0.12em;
  padding: 6px 16px;
  border-radius: 999px;
  margin-bottom: 14px;
}

.ama-section-title {
  font-size: clamp(26px, 4vw, 38px);
  font-weight: 700;
  line-height: 1.2;
  margin: 0 0 16px;
  color: var(--ama-text-light);
}

.ama-section-lead {
  font-size: clamp(15px, 2vw, 17px);
  line-height: 1.6;
  color: var(--ama-text-muted);
  margin: 0;
}

/* 1. TICKER SUPERIOR */
.ama-marquee-strip {
  background: #061A12;
  border-bottom: 1px solid rgba(16, 185, 129, 0.25);
  overflow: hidden;
  white-space: nowrap;
  padding: 8px 0;
}

.ama-marquee-track {
  display: inline-flex;
  animation: amaMarqueeScroll 25s linear infinite;
}

.ama-marquee-item {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  margin-right: 40px;
  font-size: 11px;
  font-weight: 700;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: #D1FAE5;
}

@keyframes amaMarqueeScroll {
  0% { transform: translateX(0); }
  100% { transform: translateX(-50%); }
}

/* NAVEGACIÓN LANDING */
.ama-landing-nav {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 12px 24px;
  background: rgba(11, 20, 17, 0.95);
  backdrop-filter: blur(12px);
  border-bottom: 1px solid rgba(255, 255, 255, 0.06);
  position: sticky;
  top: 0;
  z-index: 100;
}

.ama-nav-logo img {
  height: 38px;
  width: auto;
  display: block;
}

.ama-nav-trust-pill {
  display: flex;
  align-items: center;
  gap: 8px;
  background: rgba(16, 185, 129, 0.10);
  border: 1px solid rgba(16, 185, 129, 0.30);
  color: #D1FAE5;
  font-size: 12px;
  font-weight: 600;
  padding: 6px 14px;
  border-radius: 999px;
}

.ama-nav-cta-btn {
  background: linear-gradient(135deg, #FBBF24 0%, #F59E0B 100%);
  color: #0B1411;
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

.ama-nav-cta-btn:hover {
  transform: translateY(-1px);
  box-shadow: 0 6px 18px rgba(245, 158, 11, 0.50);
}

/* 2. HERO PRINCIPAL */
.ama-hero-section {
  padding: 40px 20px 60px;
  background: radial-gradient(circle at 50% 30%, rgba(16, 185, 129, 0.15) 0%, rgba(11, 20, 17, 0) 70%), var(--ama-bg);
}

.ama-hero-grid {
  max-width: 1200px;
  margin: 0 auto;
  display: grid;
  grid-template-columns: 1fr 1.15fr;
  gap: 40px;
  align-items: center;
}

.ama-hero-visual {
  position: relative;
  display: flex;
  justify-content: center;
  align-items: center;
}

.ama-visual-glow {
  position: absolute;
  width: 320px;
  height: 320px;
  background: radial-gradient(circle, rgba(16, 185, 129, 0.35) 0%, rgba(245, 158, 11, 0.15) 50%, transparent 70%);
  filter: blur(40px);
  z-index: 1;
}

.ama-main-product-img {
  position: relative;
  z-index: 2;
  max-width: 380px;
  height: auto;
  object-fit: contain;
  filter: drop-shadow(0 18px 36px rgba(16, 185, 129, 0.45));
  transition: transform 0.3s ease;
}

.ama-badge-floating {
  position: absolute;
  z-index: 3;
  display: inline-flex;
  align-items: center;
  gap: 6px;
  background: rgba(11, 20, 17, 0.85);
  backdrop-filter: blur(8px);
  border: 1px solid rgba(16, 185, 129, 0.35);
  color: #FFFFFF;
  font-size: 11px;
  font-weight: 700;
  padding: 6px 12px;
  border-radius: 999px;
  box-shadow: 0 8px 18px rgba(0, 0, 0, 0.5);
}

.ama-badge-floating.top-left { top: 12px; left: 10px; }
.ama-badge-floating.bottom-right { bottom: 12px; right: 10px; }

.ama-hero-copy {
  display: flex;
  flex-direction: column;
  gap: 18px;
}

.ama-rating-pill {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  background: rgba(255, 255, 255, 0.05);
  border: 1px solid rgba(255, 255, 255, 0.1);
  padding: 6px 14px;
  border-radius: 999px;
  width: fit-content;
}

.ama-stars { color: #FBBF24; font-size: 13px; letter-spacing: 2px; }
.ama-rating-text { font-size: 12px; color: var(--ama-text-muted); font-weight: 600; }
.ama-tag-verified {
  background: rgba(16, 185, 129, 0.2);
  color: #34D399;
  font-size: 9px;
  font-weight: 800;
  padding: 2px 6px;
  border-radius: 4px;
}

.ama-hero-headline {
  font-size: clamp(28px, 4.2vw, 44px);
  font-weight: 800;
  line-height: 1.15;
  margin: 0;
  color: #FFFFFF;
}

.ama-hero-headline span.ama-accent-gold {
  color: #FBBF24;
  background: linear-gradient(135deg, #FDE68A 0%, #F59E0B 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
}

.ama-hero-subheadline {
  font-size: clamp(15px, 2vw, 17px);
  line-height: 1.6;
  color: #D1D5DB;
  margin: 0;
}

/* PRICE BOX */
.ama-hero-price-box {
  background: rgba(16, 32, 25, 0.65);
  border: 1px solid rgba(16, 185, 129, 0.25);
  border-radius: 16px;
  padding: 22px;
  display: flex;
  flex-direction: column;
  gap: 14px;
  box-shadow: 0 12px 30px rgba(0, 0, 0, 0.4);
}

.ama-price-row {
  display: flex;
  align-items: center;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 10px;
}

.ama-price-main {
  display: flex;
  align-items: baseline;
  gap: 8px;
}

.ama-price-current {
  font-size: 32px;
  font-weight: 800;
  color: #FBBF24;
}

.ama-price-currency { font-size: 14px; font-weight: 700; color: #9CA3AF; }
.ama-price-old { font-size: 16px; color: #6B7280; text-decoration: line-through; }

.ama-discount-pill {
  background: rgba(16, 185, 129, 0.15);
  border: 1px solid #10B981;
  color: #34D399;
  font-size: 11px;
  font-weight: 800;
  padding: 4px 10px;
  border-radius: 6px;
}

.ama-shipping-note {
  display: flex;
  gap: 16px;
  font-size: 12px;
  font-weight: 600;
  color: #A7F3D0;
}

.ama-btn-cta-master {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 10px;
  background: linear-gradient(135deg, #FBBF24 0%, #F59E0B 100%);
  color: #0B1411;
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

.ama-btn-cta-master:hover {
  transform: translateY(-2px);
  box-shadow: 0 12px 30px rgba(245, 158, 11, 0.55);
}

/* 3. TRUST BAR */
.ama-trust-bar-section {
  background: rgba(16, 32, 25, 0.45);
  border-top: 1px solid rgba(255, 255, 255, 0.05);
  border-bottom: 1px solid rgba(255, 255, 255, 0.05);
  padding: 24px 20px;
}

.ama-trust-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 20px;
}

.ama-trust-card {
  display: flex;
  align-items: center;
  gap: 14px;
}

.ama-trust-icon-box {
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

.ama-trust-text h4 {
  font-size: 14px;
  font-weight: 700;
  margin: 0 0 2px;
  color: #FFFFFF;
}

.ama-trust-text p {
  font-size: 12px;
  color: var(--ama-text-muted);
  margin: 0;
}

/* 4. BENEFICIOS GRID */
.ama-benefits-section {
  background: var(--ama-bg-alt);
}

.ama-benefits-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 24px;
}

.ama-benefit-card {
  background: rgba(255, 255, 255, 0.03);
  border: 1px solid var(--ama-card-border);
  border-radius: 16px;
  padding: 28px;
  transition: all 0.25s ease;
}

.ama-benefit-card:hover {
  transform: translateY(-4px);
  border-color: var(--ama-card-hover-border);
  background: rgba(16, 185, 129, 0.06);
}

.ama-b-icon {
  width: 48px;
  height: 48px;
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  margin-bottom: 18px;
}

.ama-b-icon.emerald { background: rgba(16, 185, 129, 0.15); border: 1px solid rgba(16, 185, 129, 0.3); }
.ama-b-icon.ruby { background: rgba(239, 68, 68, 0.15); border: 1px solid rgba(239, 68, 68, 0.3); }
.ama-b-icon.gold { background: rgba(251, 191, 36, 0.15); border: 1px solid rgba(251, 191, 36, 0.3); }
.ama-b-icon.teal { background: rgba(20, 184, 166, 0.15); border: 1px solid rgba(20, 184, 166, 0.3); }
.ama-b-icon.green { background: rgba(52, 211, 153, 0.15); border: 1px solid rgba(52, 211, 153, 0.3); }
.ama-b-icon.amber { background: rgba(245, 158, 11, 0.15); border: 1px solid rgba(245, 158, 11, 0.3); }

.ama-benefit-card h3 {
  font-size: 18px;
  font-weight: 700;
  margin: 0 0 10px;
  color: #FFFFFF;
}

.ama-benefit-card p {
  font-size: 14px;
  line-height: 1.6;
  color: var(--ama-text-muted);
  margin: 0;
}

/* 5. INGREDIENTES */
.ama-ingredients-section {
  background: var(--ama-bg);
}

.ama-ing-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 20px;
  margin-bottom: 40px;
}

.ama-ing-card {
  background: rgba(16, 32, 25, 0.5);
  border: 1px solid rgba(16, 185, 129, 0.2);
  border-radius: 14px;
  padding: 24px;
  position: relative;
}

.ama-ing-badge {
  font-size: 10px;
  font-weight: 800;
  text-transform: uppercase;
  color: #FBBF24;
  letter-spacing: 0.08em;
  margin-bottom: 8px;
}

.ama-ing-card h3 {
  font-size: 17px;
  font-weight: 700;
  color: #FFFFFF;
  margin: 0 0 10px;
}

.ama-ing-card p {
  font-size: 13px;
  line-height: 1.55;
  color: #D1D5DB;
  margin: 0;
}

.ama-lifestyle-banner {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 20px;
}

.ama-lifestyle-item {
  position: relative;
  border-radius: 16px;
  overflow: hidden;
  border: 1px solid rgba(255, 255, 255, 0.1);
}

.ama-lifestyle-item img {
  width: 100%;
  height: 280px;
  object-fit: cover;
  display: block;
}

.ama-lifestyle-caption {
  position: absolute;
  bottom: 0;
  left: 0;
  right: 0;
  padding: 16px 20px;
  background: linear-gradient(to top, rgba(11, 20, 17, 0.95) 0%, rgba(11, 20, 17, 0) 100%);
  display: flex;
  flex-direction: column;
}

.ama-lifestyle-caption strong { font-size: 15px; color: #FFFFFF; }
.ama-lifestyle-caption span { font-size: 12px; color: #A7F3D0; }

/* 6. TABLA DE PAQUETES (BUNDLES) */
.ama-pricing-section {
  background: var(--ama-bg-alt);
}

.ama-bundles-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 24px;
  align-items: stretch;
}

.ama-bundle-card {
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

.ama-bundle-card:hover {
  transform: translateY(-4px);
  border-color: rgba(16, 185, 129, 0.4);
}

.ama-bundle-card.featured {
  background: linear-gradient(180deg, rgba(16, 185, 129, 0.12) 0%, rgba(11, 20, 17, 0.8) 100%);
  border: 2px solid #FBBF24;
  box-shadow: 0 16px 40px rgba(251, 191, 36, 0.15);
  transform: scale(1.03);
}

.ama-bundle-card.featured:hover {
  transform: scale(1.03) translateY(-4px);
}

.ama-bundle-ribbon {
  position: absolute;
  top: -14px;
  background: linear-gradient(135deg, #FBBF24 0%, #F59E0B 100%);
  color: #0B1411;
  font-size: 11px;
  font-weight: 800;
  letter-spacing: 0.08em;
  padding: 5px 16px;
  border-radius: 999px;
  box-shadow: 0 4px 12px rgba(245, 158, 11, 0.4);
}

.ama-bundle-badge-top {
  position: absolute;
  top: -12px;
  background: #10B981;
  color: #0B1411;
  font-size: 11px;
  font-weight: 800;
  letter-spacing: 0.08em;
  padding: 4px 14px;
  border-radius: 999px;
}

.ama-bundle-top h3 { font-size: 22px; font-weight: 700; margin: 0 0 4px; color: #FFFFFF; }
.ama-bundle-subtitle { font-size: 13px; color: var(--ama-text-muted); margin: 0 0 16px; }

.ama-bundle-img {
  width: 140px;
  height: 140px;
  object-fit: contain;
  margin: 12px 0 16px;
  filter: drop-shadow(0 8px 16px rgba(0, 0, 0, 0.5));
}

.ama-bundle-pricing {
  margin-bottom: 20px;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 4px;
}

.ama-b-old { font-size: 14px; color: #6B7280; text-decoration: line-through; }
.ama-b-current { font-size: 28px; font-weight: 800; color: #FFFFFF; }
.ama-b-current small { font-size: 14px; color: #9CA3AF; }
.ama-b-unit { font-size: 12px; color: #FBBF24; font-weight: 700; }

.ama-b-tag {
  font-size: 10px;
  font-weight: 800;
  padding: 3px 10px;
  border-radius: 4px;
  letter-spacing: 0.05em;
  margin-top: 4px;
}

.ama-b-tag.green { background: rgba(16, 185, 129, 0.15); color: #34D399; }
.ama-b-tag.gold { background: rgba(251, 191, 36, 0.15); color: #FBBF24; border: 1px solid rgba(251, 191, 36, 0.3); }
.ama-b-tag.ruby { background: rgba(239, 68, 68, 0.15); color: #F87171; border: 1px solid rgba(239, 68, 68, 0.3); }

.ama-bundle-perks {
  list-style: none;
  padding: 0;
  margin: 0 0 24px;
  font-size: 13px;
  color: #D1D5DB;
  display: flex;
  flex-direction: column;
  gap: 8px;
  text-align: left;
  width: 100%;
}

.ama-bundle-perks li { display: flex; align-items: center; gap: 8px; }

.ama-bundle-btn {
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

.ama-bundle-btn.primary {
  background: linear-gradient(135deg, #FBBF24 0%, #F59E0B 100%);
  color: #0B1411;
  box-shadow: 0 6px 18px rgba(245, 158, 11, 0.35);
}

.ama-bundle-btn.secondary {
  background: rgba(255, 255, 255, 0.08);
  color: #FFFFFF;
}

.ama-bundle-btn.secondary:hover {
  background: rgba(255, 255, 255, 0.15);
}

/* 7. PASOS */
.ama-steps-section {
  background: var(--ama-bg);
}

.ama-steps-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 24px;
}

.ama-step-card {
  background: rgba(16, 32, 25, 0.4);
  border: 1px solid rgba(16, 185, 129, 0.2);
  border-radius: 16px;
  padding: 30px 24px;
  text-align: center;
}

.ama-step-num {
  width: 44px;
  height: 44px;
  background: linear-gradient(135deg, #10B981 0%, #059669 100%);
  color: #FFFFFF;
  font-size: 18px;
  font-weight: 800;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  margin: 0 auto 16px;
}

.ama-step-card h3 { font-size: 18px; font-weight: 700; margin: 0 0 10px; color: #FFFFFF; }
.ama-step-card p { font-size: 13px; line-height: 1.6; color: var(--ama-text-muted); margin: 0; }

/* 8. FORMULARIO DIRECTO */
.ama-order-form-section {
  background: var(--ama-bg-alt);
}

.ama-order-card {
  background: rgba(11, 20, 17, 0.85);
  border: 1px solid rgba(16, 185, 129, 0.3);
  border-radius: 20px;
  padding: 32px;
  box-shadow: 0 16px 40px rgba(0, 0, 0, 0.5);
}

.ama-form-packages-block {
  margin-bottom: 24px;
}

.ama-form-label {
  display: block;
  font-size: 13px;
  font-weight: 700;
  color: #D1D5DB;
  margin-bottom: 10px;
  text-transform: uppercase;
  letter-spacing: 0.05em;
}

.ama-modal-packages {
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.ama-modal-pkg-item {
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

.ama-modal-pkg-item.active {
  background: rgba(16, 185, 129, 0.12);
  border-color: #10B981;
}

.ama-modal-pkg-item input { margin-right: 12px; accent-color: #10B981; }

.ama-modal-pkg-info strong {
  display: block;
  font-size: 14px;
  color: #FFFFFF;
}

.ama-modal-pkg-info span {
  font-size: 12px;
  color: #9CA3AF;
}

.ama-modal-pkg-price {
  font-size: 16px;
  font-weight: 800;
  color: #FBBF24;
}

.ama-form-group {
  margin-bottom: 16px;
}

.ama-form-group label {
  display: block;
  font-size: 12px;
  font-weight: 600;
  color: #E5E7EB;
  margin-bottom: 6px;
}

.ama-form-group input,
.ama-form-group select {
  width: 100%;
  background: rgba(0, 0, 0, 0.35);
  border: 1px solid rgba(255, 255, 255, 0.15);
  border-radius: 10px;
  padding: 12px 14px;
  color: #FFFFFF;
  font-size: 14px;
  box-sizing: border-box;
}

.ama-form-group input:focus,
.ama-form-group select:focus {
  outline: none;
  border-color: #10B981;
}

.ama-form-row {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 16px;
}

.ama-order-summary {
  background: rgba(16, 185, 129, 0.08);
  border: 1px dashed rgba(16, 185, 129, 0.3);
  border-radius: 12px;
  padding: 16px;
  margin: 20px 0;
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.ama-sum-row {
  display: flex;
  justify-content: space-between;
  font-size: 13px;
  color: #D1D5DB;
}

.ama-sum-row.total {
  border-top: 1px solid rgba(255, 255, 255, 0.1);
  padding-top: 8px;
  margin-top: 4px;
  font-size: 16px;
  font-weight: 800;
  color: #FFFFFF;
}

.ama-sum-row.total strong { color: #FBBF24; }
.ama-free-shipping { color: #34D399; }

.ama-form-submit-btn {
  width: 100%;
  background: linear-gradient(135deg, #FBBF24 0%, #F59E0B 100%);
  color: #0B1411;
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

.ama-form-submit-btn:hover {
  transform: translateY(-2px);
  box-shadow: 0 12px 30px rgba(245, 158, 11, 0.55);
}

.ama-form-security-note {
  text-align: center;
  font-size: 11px;
  color: #9CA3AF;
  margin: 14px 0 0;
}

/* 9. REVIEWS */
.ama-reviews-section {
  background: var(--ama-bg);
}

.ama-reviews-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 24px;
}

.ama-review-card {
  background: rgba(16, 32, 25, 0.4);
  border: 1px solid rgba(16, 185, 129, 0.2);
  border-radius: 16px;
  padding: 24px;
}

.ama-rev-top {
  display: flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 12px;
  position: relative;
}

.ama-rev-avatar {
  width: 38px;
  height: 38px;
  border-radius: 50%;
  background: linear-gradient(135deg, #10B981 0%, #059669 100%);
  color: #FFFFFF;
  font-size: 13px;
  font-weight: 800;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}

.ama-rev-top h4 { font-size: 14px; font-weight: 700; margin: 0; color: #FFFFFF; }
.ama-rev-city { font-size: 11px; color: #9CA3AF; }
.ama-verified-badge {
  margin-left: auto;
  font-size: 10px;
  font-weight: 700;
  color: #34D399;
  background: rgba(16, 185, 129, 0.15);
  padding: 2px 6px;
  border-radius: 4px;
}

.ama-rev-stars { color: #FBBF24; font-size: 13px; margin-bottom: 10px; letter-spacing: 2px; }
.ama-rev-text { font-size: 13px; line-height: 1.6; color: #D1D5DB; margin: 0; }

/* 10. FAQ */
.ama-faq-section {
  background: var(--ama-bg-alt);
}

.ama-faq-list {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.ama-faq-item {
  background: rgba(16, 32, 25, 0.4);
  border: 1px solid rgba(16, 185, 129, 0.2);
  border-radius: 12px;
  overflow: hidden;
}

.ama-faq-item summary {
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

.ama-faq-item summary::-webkit-details-marker { display: none; }
.ama-faq-item summary::after {
  content: "+";
  font-size: 20px;
  font-weight: 400;
  color: #10B981;
}

.ama-faq-item[open] summary::after {
  content: "−";
}

.ama-faq-answer {
  padding: 0 20px 18px;
  font-size: 14px;
  line-height: 1.6;
  color: #D1D5DB;
}

.ama-faq-answer p { margin: 0; }

/* 11. MODAL DE PEDIDO RÁPIDO */
.ama-order-modal-overlay {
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

.ama-order-modal-overlay.open {
  display: flex;
}

.ama-modal-container {
  background: #0B1411;
  border: 1px solid rgba(16, 185, 129, 0.35);
  border-radius: 20px;
  max-width: 520px;
  width: 100%;
  max-height: 90vh;
  overflow-y: auto;
  padding: 28px;
  position: relative;
  box-shadow: 0 20px 50px rgba(0, 0, 0, 0.7);
}

.ama-modal-close-btn {
  position: absolute;
  top: 14px;
  right: 16px;
  background: none;
  border: none;
  color: #9CA3AF;
  font-size: 24px;
  cursor: pointer;
}

.ama-modal-header {
  text-align: center;
  margin-bottom: 20px;
}

.ama-modal-header h3 {
  font-size: 20px;
  font-weight: 800;
  margin: 8px 0 4px;
  color: #FFFFFF;
}

.ama-modal-header p {
  font-size: 12px;
  color: #9CA3AF;
  margin: 0;
}

/* 12. BARRA FLOTANTE MÓVIL */
.ama-sticky-bottom-bar {
  position: fixed;
  bottom: 0;
  left: 0;
  right: 0;
  background: rgba(11, 20, 17, 0.95);
  backdrop-filter: blur(12px);
  border-top: 1px solid rgba(16, 185, 129, 0.25);
  padding: 10px 16px;
  z-index: 99;
  display: none;
}

.ama-sticky-content {
  display: flex;
  align-items: center;
  justify-content: space-between;
  max-width: 600px;
  margin: 0 auto;
}

.ama-sticky-info {
  display: flex;
  flex-direction: column;
}

.ama-sticky-label { font-size: 11px; color: #9CA3AF; }
.ama-sticky-price { font-size: 16px; font-weight: 800; color: #FBBF24; }

.ama-sticky-btn {
  display: flex;
  align-items: center;
  gap: 6px;
  background: linear-gradient(135deg, #FBBF24 0%, #F59E0B 100%);
  color: #0B1411;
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
  .ama-hero-grid { grid-template-columns: 1fr; gap: 24px; text-align: center; }
  .ama-hero-copy { align-items: center; }
  .ama-rating-pill { margin: 0 auto; }
  .ama-trust-grid { grid-template-columns: repeat(2, 1fr); }
  .ama-benefits-grid { grid-template-columns: 1fr; }
  .ama-ing-grid { grid-template-columns: 1fr; }
  .ama-lifestyle-banner { grid-template-columns: 1fr; }
  .ama-bundles-grid { grid-template-columns: 1fr; }
  .ama-bundle-card.featured { transform: none; }
  .ama-bundle-card.featured:hover { transform: translateY(-4px); }
  .ama-steps-grid { grid-template-columns: 1fr; }
  .ama-reviews-grid { grid-template-columns: 1fr; }
}

@media (max-width: 600px) {
  .ama-landing-nav { padding: 10px 14px; }
  .ama-nav-trust-pill { display: none; }
  .ama-nav-cta-btn { padding: 8px 12px; font-size: 11px; }

  /* CERO ESPACIO MUERTO EN HERO MÓVIL */
  .ama-hero-section {
    min-height: auto !important;
    padding: 10px 16px 24px !important;
  }

  .ama-hero-visual {
    margin-bottom: 6px;
  }

  .ama-main-product-img {
    max-width: 185px !important;
    max-height: 235px !important;
    object-fit: contain !important;
    filter: drop-shadow(0 14px 28px rgba(16, 185, 129, 0.40)) !important;
  }

  .ama-visual-glow {
    width: 200px;
    height: 200px;
  }

  .ama-badge-floating {
    font-size: 10px;
    padding: 4px 8px;
  }

  .ama-hero-headline {
    font-size: 24px;
    line-height: 1.2;
  }

  .ama-hero-subheadline {
    font-size: 14px;
    line-height: 1.5;
  }

  .ama-hero-price-box {
    padding: 16px;
    width: 100%;
    box-sizing: border-box;
  }

  .ama-price-current { font-size: 26px; }

  .ama-trust-grid { grid-template-columns: 1fr; }
  .ama-form-row { grid-template-columns: 1fr; }
  .ama-order-card { padding: 20px 16px; }

  .ama-sticky-bottom-bar {
    display: block;
  }

  body.is-landing-amalaki {
    padding-bottom: 70px !important;
  }
}
'''

with open("shopify-theme/assets/landing-amalaki.css", "w", encoding="utf-8") as f:
    f.write(css_content.strip() + "\n")

print("Created shopify-theme/assets/landing-amalaki.css successfully!")
