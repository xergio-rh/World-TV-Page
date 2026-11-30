css_content = '''/* ============================================================
   LANDING PAGE INOSITOL (OREBITOL) - LUXURY ROSE NOIR EDITION
   World TV Colombia - Alta Conversión y Rendimiento Móvil
============================================================ */

:root {
  --ino-bg: #130914;
  --ino-bg-alt: #1A0B1D;
  --ino-card-bg: rgba(255, 255, 255, 0.04);
  --ino-card-border: rgba(244, 114, 182, 0.18);
  --ino-card-hover-border: rgba(244, 114, 182, 0.45);
  --ino-rose: #F472B6;
  --ino-magenta: #EC4899;
  --ino-deep-rose: #BE185D;
  --ino-gold: #FBBF24;
  --ino-emerald: #10B981;
  --ino-text-light: #FFFFFF;
  --ino-lavender: #E2E8F0;
  --ino-lavender-dim: #94A3B8;
  --ino-glow: rgba(236, 72, 153, 0.35);
}

body.is-landing-inositol {
  background-color: var(--ino-bg) !important;
  color: var(--ino-text-light) !important;
  font-family: 'Assistant', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif !important;
  margin: 0;
  padding: 0;
  overflow-x: hidden;
}

body.is-landing-inositol h1,
body.is-landing-inositol h2,
body.is-landing-inositol h3,
body.is-landing-inositol h4 {
  font-family: 'Arsenal', serif !important;
  letter-spacing: -0.02em;
}

.ino-inositol-section {
  position: relative;
  box-sizing: border-box;
}

.ino-section-container {
  max-width: 1200px;
  margin: 0 auto;
  padding: 60px 20px;
}

.ino-section-container.small {
  max-width: 820px;
}

.ino-section-header {
  text-align: center;
  max-width: 760px;
  margin: 0 auto 40px;
}

.ino-section-badge {
  display: inline-block;
  background: rgba(244, 114, 182, 0.12);
  border: 1px solid var(--ino-rose);
  color: var(--ino-rose);
  font-size: 11px;
  font-weight: 800;
  text-transform: uppercase;
  letter-spacing: 1.5px;
  padding: 5px 14px;
  border-radius: 999px;
  margin-bottom: 12px;
}

.ino-section-title {
  font-size: clamp(26px, 4vw, 38px);
  font-weight: 800;
  color: #FFFFFF;
  line-height: 1.25;
  margin: 0 0 12px;
}

.ino-section-lead {
  font-size: 15.5px;
  color: var(--ino-lavender-dim);
  line-height: 1.55;
  margin: 0;
}

/* 1. TICKER SUPERIOR */
.ino-marquee-strip {
  background: linear-gradient(90deg, #9D174D 0%, #BE185D 50%, #9D174D 100%);
  color: #FFFFFF;
  padding: 6px 0;
  overflow: hidden;
  white-space: nowrap;
  font-size: 11.5px;
  font-weight: 800;
  letter-spacing: 0.5px;
}

.ino-marquee-track {
  display: inline-flex;
  gap: 32px;
  animation: inoTickerScroll 22s linear infinite;
}

.ino-marquee-item {
  display: inline-flex;
  align-items: center;
  gap: 7px;
}

@keyframes inoTickerScroll {
  0% { transform: translateX(0); }
  100% { transform: translateX(-50%); }
}

/* 2. NAVEGACIÓN PRINCIPAL */
.ino-landing-nav {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 10px 24px;
  background: rgba(19, 9, 20, 0.95);
  border-bottom: 1px solid rgba(244, 114, 182, 0.18);
  position: sticky;
  top: 0;
  z-index: 90;
  backdrop-filter: blur(12px);
}

.ino-nav-logo img {
  height: 38px;
  width: auto;
  display: block;
}

.ino-nav-trust-pill {
  display: flex;
  align-items: center;
  gap: 6px;
  background: rgba(244, 114, 182, 0.1);
  border: 1px solid rgba(244, 114, 182, 0.3);
  padding: 5px 14px;
  border-radius: 999px;
  color: #FCE7F3;
  font-size: 11.5px;
  font-weight: 700;
}

.ino-nav-cta-btn {
  background: linear-gradient(135deg, #EC4899 0%, #BE185D 100%);
  color: #FFFFFF;
  font-weight: 800;
  font-size: 12px;
  padding: 8px 16px;
  border-radius: 8px;
  border: none;
  cursor: pointer;
  letter-spacing: 0.5px;
  text-transform: uppercase;
  transition: transform 0.2s, box-shadow 0.2s;
  box-shadow: 0 4px 14px rgba(236, 72, 153, 0.4);
}

.ino-nav-cta-btn:hover {
  transform: translateY(-1px);
  box-shadow: 0 6px 18px rgba(236, 72, 153, 0.6);
}

/* 3. HERO SECTION */
.ino-hero-section {
  padding: 30px 20px 50px;
  background: radial-gradient(circle at 50% 20%, rgba(236, 72, 153, 0.15) 0%, transparent 60%);
}

.ino-hero-grid {
  max-width: 1140px;
  margin: 0 auto;
  display: grid;
  grid-template-columns: 1fr 1fr;
  align-items: center;
  gap: 40px;
}

.ino-hero-visual {
  position: relative;
  display: flex;
  justify-content: center;
  align-items: center;
}

.ino-visual-glow {
  position: absolute;
  width: 320px;
  height: 320px;
  border-radius: 50%;
  background: radial-gradient(circle, var(--ino-glow) 0%, transparent 70%);
  filter: blur(28px);
  z-index: 1;
  pointer-events: none;
}

.ino-main-product-img {
  position: relative;
  z-index: 2;
  max-width: 380px;
  width: 100%;
  height: auto;
  filter: drop-shadow(0 16px 36px rgba(236, 72, 153, 0.45));
}

.ino-badge-floating {
  position: absolute;
  z-index: 3;
  display: flex;
  align-items: center;
  gap: 6px;
  background: rgba(19, 9, 20, 0.88);
  border: 1px solid var(--ino-card-border);
  padding: 6px 12px;
  border-radius: 999px;
  font-size: 11px;
  font-weight: 700;
  color: #FFFFFF;
  backdrop-filter: blur(10px);
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.4);
}

.ino-badge-floating.top-left {
  top: 10px;
  left: 0;
}

.ino-badge-floating.bottom-right {
  bottom: 15px;
  right: 0;
}

.ino-hero-copy {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.ino-rating-proof {
  display: flex;
  align-items: center;
  gap: 8px;
}

.ino-stars-svg-row {
  display: inline-flex;
  gap: 2px;
}

.ino-rating-text {
  font-size: 12.5px;
  color: #FFFFFF;
  font-weight: 700;
}

.ino-verified-pill {
  background: rgba(16, 185, 129, 0.15);
  border: 1px solid #10B981;
  color: #34D399;
  font-size: 9.5px;
  font-weight: 800;
  padding: 2px 7px;
  border-radius: 999px;
  text-transform: uppercase;
}

.ino-hero-headline {
  font-size: clamp(24px, 3.5vw, 38px);
  font-weight: 900;
  color: #FFFFFF;
  line-height: 1.2;
  margin: 0;
}

.ino-accent-rose {
  color: var(--ino-rose);
  text-shadow: 0 0 20px rgba(244, 114, 182, 0.4);
}

.ino-hero-subheadline {
  font-size: 14.5px;
  color: var(--ino-lavender);
  line-height: 1.5;
  margin: 0;
}

.ino-hero-subheadline strong {
  color: #FFFFFF;
}

/* CAJA DE PRECIO Y OFERTA HERO */
.ino-offer-launch-box {
  background: linear-gradient(145deg, rgba(33, 15, 36, 0.8) 0%, rgba(20, 9, 22, 0.95) 100%);
  border: 1.5px solid rgba(244, 114, 182, 0.35);
  border-radius: 14px;
  padding: 14px 18px;
  box-shadow: 0 10px 30px rgba(0, 0, 0, 0.5), inset 0 0 20px rgba(236, 72, 153, 0.1);
  margin-top: 6px;
}

.ino-price-row {
  display: flex;
  align-items: baseline;
  gap: 10px;
}

.ino-price-current {
  font-size: 30px;
  font-weight: 900;
  color: #FFFFFF;
}

.ino-price-current small {
  font-size: 14px;
  color: var(--ino-rose);
}

.ino-price-old {
  font-size: 16px;
  color: #94A3B8;
  text-decoration: line-through;
}

.ino-discount-tag {
  background: rgba(236, 72, 153, 0.2);
  border: 1px solid var(--ino-rose);
  color: #FCE7F3;
  font-size: 10.5px;
  font-weight: 800;
  padding: 2px 7px;
  border-radius: 6px;
}

.ino-offer-meta-row {
  display: flex;
  align-items: center;
  gap: 14px;
  font-size: 11.5px;
  color: #34D399;
  font-weight: 700;
  margin-top: 6px;
}

.ino-meta-item {
  display: inline-flex;
  align-items: center;
  gap: 4px;
}

.ino-btn-cta-master {
  width: 100%;
  background: linear-gradient(135deg, #EC4899 0%, #BE185D 100%);
  color: #FFFFFF;
  border: none;
  font-size: 16px;
  font-weight: 900;
  padding: 14px 22px;
  border-radius: 12px;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 10px;
  margin-top: 12px;
  text-transform: uppercase;
  letter-spacing: 0.5px;
  box-shadow: 0 8px 24px rgba(236, 72, 153, 0.45);
  transition: transform 0.2s, box-shadow 0.2s;
}

.ino-btn-cta-master:hover {
  transform: translateY(-2px);
  box-shadow: 0 12px 30px rgba(236, 72, 153, 0.65);
}

/* 4. BARRA DE SELLOS Y CONFIANZA */
.ino-trust-bar-section {
  padding: 24px 20px;
  max-width: 1200px;
  margin: 0 auto;
}

.ino-trust-bar-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 14px;
}

.ino-trust-badge-card {
  background: var(--ino-card-bg);
  border: 1px solid var(--ino-card-border);
  border-radius: 12px;
  padding: 14px 16px;
  display: flex;
  align-items: center;
  gap: 12px;
  transition: transform 0.25s ease, border-color 0.25s ease;
}

.ino-trust-badge-card:hover {
  transform: translateY(-2px);
  border-color: var(--ino-card-hover-border);
}

.ino-trust-badge-icon {
  width: 42px;
  height: 42px;
  border-radius: 10px;
  background: rgba(244, 114, 182, 0.14);
  border: 1px solid rgba(244, 114, 182, 0.25);
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}

.ino-trust-badge-info strong {
  display: block;
  font-size: 13px;
  font-weight: 800;
  color: #FFFFFF;
  margin-bottom: 2px;
}

.ino-trust-badge-info span {
  font-size: 11px;
  color: var(--ino-lavender-dim);
  line-height: 1.3;
}

/* 5. SECCIÓN BENEFICIOS */
.ino-benefits-section {
  background: linear-gradient(180deg, transparent 0%, rgba(26, 11, 29, 0.6) 100%);
}

.ino-benefits-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 22px;
}

.ino-benefit-card {
  background: var(--ino-card-bg);
  border: 1px solid var(--ino-card-border);
  border-radius: 16px;
  padding: 28px 22px;
  position: relative;
  transition: transform 0.25s, border-color 0.25s;
}

.ino-benefit-card:hover {
  transform: translateY(-4px);
  border-color: var(--ino-card-hover-border);
}

.ino-benefit-card.featured {
  border: 2px solid var(--ino-rose);
  background: linear-gradient(145deg, rgba(42, 17, 46, 0.8) 0%, rgba(20, 9, 22, 0.95) 100%);
  box-shadow: 0 12px 36px rgba(0, 0, 0, 0.5), 0 0 25px rgba(244, 114, 182, 0.25);
}

.ino-card-badge-top {
  position: absolute;
  top: -12px;
  left: 20px;
  background: var(--ino-rose);
  color: #130914;
  font-size: 10px;
  font-weight: 900;
  padding: 3px 10px;
  border-radius: 999px;
  text-transform: uppercase;
  letter-spacing: 0.5px;
}

.ino-benefit-icon-box {
  width: 48px;
  height: 48px;
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  margin-bottom: 16px;
}

.ino-benefit-icon-box.danger {
  background: rgba(244, 63, 94, 0.12);
  border: 1px solid rgba(244, 63, 94, 0.3);
}

.ino-benefit-icon-box.star {
  background: rgba(244, 114, 182, 0.18);
  border: 1.5px solid var(--ino-rose);
  box-shadow: 0 0 15px rgba(244, 114, 182, 0.35);
}

.ino-benefit-icon-box.muted {
  background: rgba(167, 139, 250, 0.12);
  border: 1px solid rgba(167, 139, 250, 0.3);
}

.ino-benefit-card h3 {
  font-size: 18px;
  color: #FFFFFF;
  margin: 0 0 10px;
}

.ino-benefit-card p {
  font-size: 13.5px;
  color: var(--ino-lavender-dim);
  line-height: 1.55;
  margin: 0;
}

/* 6. INGREDIENTES */
.ino-ingredients-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 18px;
}

.ino-ing-card {
  background: var(--ino-card-bg);
  border: 1px solid var(--ino-card-border);
  border-radius: 14px;
  padding: 20px;
  display: flex;
  align-items: center;
  gap: 18px;
  transition: transform 0.25s, border-color 0.25s;
}

.ino-ing-card:hover {
  transform: translateY(-2px);
  border-color: var(--ino-card-hover-border);
}

.ino-ing-img-wrap {
  width: 75px;
  height: 75px;
  border-radius: 12px;
  background: rgba(244, 114, 182, 0.1);
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
  border: 1px solid rgba(244, 114, 182, 0.2);
}

.ino-ing-img-wrap img {
  max-width: 65px;
  max-height: 65px;
  object-fit: contain;
}

.ino-ing-content h4 {
  font-size: 17px;
  color: #FFFFFF;
  margin: 0 0 4px;
}

.ino-ing-role {
  display: block;
  font-size: 11.5px;
  color: var(--ino-rose);
  font-weight: 800;
  text-transform: uppercase;
  margin-bottom: 6px;
  letter-spacing: 0.5px;
}

.ino-ing-content p {
  font-size: 13px;
  color: var(--ino-lavender-dim);
  line-height: 1.45;
  margin: 0;
}

/* 7. PAQUETES Y PRECIOS */
.ino-bundles-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 22px;
  align-items: stretch;
}

.ino-bundle-card {
  background: var(--ino-card-bg);
  border: 1.5px solid var(--ino-card-border);
  border-radius: 18px;
  padding: 28px 22px;
  display: flex;
  flex-direction: column;
  align-items: center;
  text-align: center;
  position: relative;
  cursor: pointer;
  transition: transform 0.25s, box-shadow 0.25s, border-color 0.25s;
}

.ino-bundle-card:hover {
  transform: translateY(-4px);
  border-color: var(--ino-rose);
}

.ino-bundle-card.featured {
  border: 2px solid var(--ino-rose);
  background: linear-gradient(155deg, rgba(46, 18, 51, 0.85) 0%, rgba(20, 9, 22, 0.95) 100%);
  box-shadow: 0 16px 40px rgba(0, 0, 0, 0.6), 0 0 30px rgba(244, 114, 182, 0.35);
}

.ino-bundle-ribbon {
  position: absolute;
  top: -13px;
  background: var(--ino-rose);
  color: #130914;
  font-size: 11px;
  font-weight: 900;
  padding: 4px 14px;
  border-radius: 999px;
  text-transform: uppercase;
  letter-spacing: 0.5px;
  box-shadow: 0 4px 12px rgba(244, 114, 182, 0.4);
}

.ino-bundle-badge-top {
  position: absolute;
  top: -12px;
  background: #10B981;
  color: #030816;
  font-size: 10.5px;
  font-weight: 900;
  padding: 3px 12px;
  border-radius: 999px;
  text-transform: uppercase;
}

.ino-bundle-top h3 {
  font-size: 21px;
  color: #FFFFFF;
  margin: 0;
}

.ino-bundle-subtitle {
  font-size: 12px;
  color: var(--ino-lavender-dim);
  margin-top: 3px;
  font-weight: 600;
}

.ino-bundle-img {
  max-width: 170px;
  height: 170px;
  object-fit: contain;
  margin: 14px 0;
  filter: drop-shadow(0 10px 18px rgba(0, 0, 0, 0.5));
}

.ino-bundle-pricing {
  margin-bottom: 16px;
}

.ino-b-old {
  font-size: 14px;
  color: #94A3B8;
  text-decoration: line-through;
  display: block;
}

.ino-b-current {
  font-size: 28px;
  font-weight: 900;
  color: #FFFFFF;
  line-height: 1.1;
  margin: 2px 0;
}

.ino-b-current small {
  font-size: 13px;
  color: var(--ino-rose);
}

.ino-b-unit {
  font-size: 12px;
  color: #FCE7F3;
  display: block;
  margin: 2px 0 4px;
}

.ino-b-tag {
  display: inline-block;
  font-size: 10px;
  font-weight: 800;
  padding: 3px 8px;
  border-radius: 6px;
  margin-top: 4px;
}

.ino-b-tag.green {
  background: rgba(16, 185, 129, 0.15);
  color: #34D399;
  border: 1px solid rgba(16, 185, 129, 0.3);
}

.ino-b-tag.gold {
  background: rgba(244, 114, 182, 0.2);
  color: #FCE7F3;
  border: 1px solid var(--ino-rose);
}

.ino-b-tag.purple {
  background: rgba(236, 72, 153, 0.2);
  color: #F472B6;
  border: 1px solid rgba(236, 72, 153, 0.35);
}

.ino-bundle-perks {
  list-style: none;
  padding: 0;
  margin: 0 0 20px;
  text-align: left;
  width: 100%;
}

.ino-bundle-perks li {
  font-size: 12.5px;
  color: var(--ino-lavender);
  padding: 4px 0;
  border-bottom: 1px solid rgba(255, 255, 255, 0.05);
}

.ino-bundle-btn {
  width: 100%;
  padding: 12px;
  border-radius: 10px;
  font-size: 13.5px;
  font-weight: 800;
  cursor: pointer;
  border: none;
  text-transform: uppercase;
  margin-top: auto;
  transition: transform 0.2s;
}

.ino-bundle-btn.primary {
  background: linear-gradient(135deg, #EC4899 0%, #BE185D 100%);
  color: #FFFFFF;
  box-shadow: 0 6px 18px rgba(236, 72, 153, 0.45);
}

.ino-bundle-btn.secondary {
  background: rgba(244, 114, 182, 0.15);
  color: #FFFFFF;
  border: 1px solid rgba(244, 114, 182, 0.3);
}

/* 8. PASOS DE COMPRA */
.ino-steps-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 20px;
}

.ino-step-card {
  background: var(--ino-card-bg);
  border: 1px solid var(--ino-card-border);
  border-radius: 14px;
  padding: 24px 20px;
  text-align: center;
}

.ino-step-number {
  width: 44px;
  height: 44px;
  border-radius: 50%;
  background: var(--ino-rose);
  color: #130914;
  font-size: 20px;
  font-weight: 900;
  display: flex;
  align-items: center;
  justify-content: center;
  margin: 0 auto 14px;
}

.ino-step-card h4 {
  font-size: 17px;
  color: #FFFFFF;
  margin: 0 0 6px;
}

.ino-step-card p {
  font-size: 13px;
  color: var(--ino-lavender-dim);
  margin: 0;
  line-height: 1.45;
}

/* 9. FORMULARIO DIRECTO INLINE */
.ino-order-card {
  background: linear-gradient(155deg, rgba(31, 14, 34, 0.95) 0%, rgba(19, 9, 21, 0.98) 100%);
  border: 1.5px solid rgba(244, 114, 182, 0.3);
  border-radius: 20px;
  padding: 32px 28px;
  box-shadow: 0 16px 40px rgba(0, 0, 0, 0.6);
}

.ino-form-label {
  display: block;
  font-size: 13px;
  font-weight: 800;
  color: #FFFFFF;
  margin-bottom: 10px;
  text-transform: uppercase;
  letter-spacing: 0.5px;
}

.ino-modal-packages {
  display: flex;
  flex-direction: column;
  gap: 8px;
  margin-bottom: 18px;
}

.ino-modal-pkg-item {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 10px 14px;
  background: rgba(255, 255, 255, 0.03);
  border: 1.5px solid rgba(244, 114, 182, 0.2);
  border-radius: 10px;
  cursor: pointer;
  transition: border-color 0.2s, background 0.2s;
}

.ino-modal-pkg-item.active {
  border-color: var(--ino-rose);
  background: rgba(244, 114, 182, 0.12);
}

.ino-modal-pkg-item input {
  margin-right: 10px;
  accent-color: var(--ino-rose);
}

.ino-modal-pkg-info strong {
  display: block;
  font-size: 13px;
  color: #FFFFFF;
}

.ino-modal-pkg-info span {
  font-size: 11px;
  color: var(--ino-lavender-dim);
}

.ino-modal-pkg-price {
  font-size: 15px;
  font-weight: 800;
  color: var(--ino-rose);
}

.ino-form-group {
  margin-bottom: 14px;
}

.ino-form-group label {
  display: block;
  font-size: 12px;
  font-weight: 700;
  color: var(--ino-lavender);
  margin-bottom: 5px;
}

.ino-form-group input,
.ino-form-group select {
  width: 100%;
  padding: 11px 14px;
  background: rgba(0, 0, 0, 0.4);
  border: 1px solid rgba(244, 114, 182, 0.25);
  border-radius: 8px;
  color: #FFFFFF;
  font-size: 13.5px;
  box-sizing: border-box;
}

.ino-form-group input:focus,
.ino-form-group select:focus {
  outline: none;
  border-color: var(--ino-rose);
  box-shadow: 0 0 10px rgba(244, 114, 182, 0.3);
}

.ino-form-row-2 {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 12px;
}

.ino-form-submit-btn {
  width: 100%;
  background: linear-gradient(135deg, #EC4899 0%, #BE185D 100%);
  color: #FFFFFF;
  border: none;
  font-size: 15px;
  font-weight: 900;
  padding: 14px 20px;
  border-radius: 10px;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 10px;
  text-transform: uppercase;
  margin-top: 10px;
  box-shadow: 0 8px 22px rgba(236, 72, 153, 0.45);
}

/* 10. RESEÑAS */
.ino-reviews-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 20px;
}

.ino-review-card {
  background: var(--ino-card-bg);
  border: 1px solid var(--ino-card-border);
  border-radius: 14px;
  padding: 22px;
}

.ino-review-top {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 12px;
}

.ino-rev-verified {
  font-size: 10px;
  color: #34D399;
  font-weight: 800;
  text-transform: uppercase;
}

.ino-rev-text {
  font-size: 13px;
  color: var(--ino-lavender);
  line-height: 1.5;
  margin: 0 0 16px;
  font-style: italic;
}

.ino-rev-author strong {
  display: block;
  font-size: 13.5px;
  color: #FFFFFF;
}

.ino-rev-author span {
  font-size: 11.5px;
  color: var(--ino-lavender-dim);
}

/* 11. FAQ ACCORDION */
.ino-faq-accordion {
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.ino-faq-item {
  background: var(--ino-card-bg);
  border: 1px solid var(--ino-card-border);
  border-radius: 12px;
  overflow: hidden;
  cursor: pointer;
}

.ino-faq-question {
  padding: 16px 20px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  font-weight: 700;
  font-size: 14px;
  color: #FFFFFF;
}

.ino-faq-question svg {
  transition: transform 0.25s ease;
  flex-shrink: 0;
  color: var(--ino-rose);
}

.ino-faq-item.active .ino-faq-question svg {
  transform: rotate(180deg);
}

.ino-faq-answer {
  padding: 0 20px 18px;
  font-size: 13px;
  line-height: 1.55;
  color: var(--ino-lavender-dim);
  display: none;
}

.ino-faq-item.active .ino-faq-answer {
  display: block;
}

/* 12. BARRA FLOTANTE MÓVIL (STICKY BUY BAR) */
.ino-sticky-bar {
  display: none;
  position: fixed;
  bottom: 0;
  left: 0;
  right: 0;
  background: rgba(19, 9, 21, 0.96);
  border-top: 1px solid rgba(244, 114, 182, 0.25);
  padding: 8px 16px;
  z-index: 100;
  backdrop-filter: blur(14px);
  box-shadow: 0 -4px 20px rgba(0, 0, 0, 0.6);
  align-items: center;
  justify-content: space-between;
  gap: 12px;
}

.ino-sticky-info {
  display: flex;
  flex-direction: column;
}

.ino-sticky-info strong {
  font-size: 16px;
  color: #FFFFFF;
}

.ino-sticky-info span {
  font-size: 10.5px;
  color: #34D399;
  font-weight: 600;
}

.ino-sticky-btn {
  background: linear-gradient(135deg, #EC4899 0%, #BE185D 100%);
  color: #FFFFFF;
  border: none;
  font-size: 13px;
  font-weight: 900;
  padding: 10px 18px;
  border-radius: 8px;
  cursor: pointer;
  text-transform: uppercase;
  letter-spacing: 0.5px;
}

/* FOOTER */
.ino-landing-footer {
  border-top: 1px solid rgba(244, 114, 182, 0.15);
  padding: 30px 20px;
  text-align: center;
  font-size: 12px;
  color: var(--ino-lavender-dim);
}

.ino-footer-logo img {
  height: 32px;
  width: auto;
  margin-bottom: 10px;
}

.ino-footer-copy {
  margin: 0 0 6px;
}

.ino-footer-disclaimer {
  margin: 0;
  font-size: 10.5px;
  opacity: 0.7;
}

/* MODAL DE PEDIDO RÁPIDO */
.ino-order-modal-overlay {
  display: none;
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(0, 0, 0, 0.85);
  z-index: 1000;
  backdrop-filter: blur(8px);
  align-items: center;
  justify-content: center;
  padding: 16px;
}

.ino-order-modal-overlay.active {
  display: flex;
}

.ino-modal-container {
  background: linear-gradient(155deg, #220F25 0%, #130914 100%);
  border: 1.5px solid rgba(244, 114, 182, 0.35);
  border-radius: 18px;
  max-width: 500px;
  width: 100%;
  max-height: 90vh;
  overflow-y: auto;
  padding: 24px;
  position: relative;
  box-shadow: 0 20px 50px rgba(0, 0, 0, 0.8);
}

.ino-modal-close-btn {
  position: absolute;
  top: 14px;
  right: 14px;
  background: rgba(255, 255, 255, 0.08);
  border: none;
  color: #FFFFFF;
  width: 30px;
  height: 30px;
  border-radius: 50%;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
}

.ino-modal-header {
  text-align: center;
  margin-bottom: 18px;
}

.ino-modal-header h3 {
  font-size: 20px;
  color: #FFFFFF;
  margin: 0 0 4px;
}

.ino-modal-header p {
  font-size: 12px;
  color: var(--ino-lavender-dim);
  margin: 0;
}

/* ============================================================
   RESPONSIVE DESIGN (DESKTOP / TABLET / MÓVIL)
============================================================ */

@media (max-width: 992px) {
  .ino-hero-grid {
    grid-template-columns: 1fr;
    text-align: center;
    gap: 24px;
  }
  .ino-hero-copy {
    align-items: center;
  }
  .ino-rating-proof,
  .ino-price-row,
  .ino-offer-meta-row {
    justify-content: center;
  }
  .ino-trust-bar-grid {
    grid-template-columns: repeat(2, 1fr);
  }
  .ino-benefits-grid,
  .ino-bundles-grid,
  .ino-reviews-grid,
  .ino-steps-grid {
    grid-template-columns: 1fr;
    max-width: 500px;
    margin: 0 auto;
  }
  .ino-ingredients-grid {
    grid-template-columns: 1fr;
  }
}

/* MÓVIL ULTRA-OPTIMIZADO (DESPEJADO ABOVE THE FOLD) */
@media (max-width: 600px) {
  .ino-marquee-strip {
    padding: 4px 0 !important;
    font-size: 10px !important;
  }

  .ino-landing-nav {
    padding: 6px 14px !important;
  }

  .ino-nav-logo img {
    height: 32px !important;
  }

  .ino-nav-trust-pill {
    display: none !important;
  }

  .ino-nav-cta-btn {
    padding: 7px 12px !important;
    font-size: 11px !important;
    border-radius: 8px !important;
  }

  .ino-hero-section {
    padding: 16px 16px 40px !important;
    min-height: calc(100vh - 80px) !important;
    display: flex !important;
    flex-direction: column !important;
    justify-content: center !important;
    box-sizing: border-box !important;
  }

  .ino-hero-grid {
    gap: 14px !important;
  }

  .ino-visual-glow {
    width: 210px !important;
    height: 210px !important;
    filter: blur(22px) !important;
  }

  .ino-main-product-img {
    max-width: 185px !important;
    max-height: 235px !important;
    filter: drop-shadow(0 14px 32px rgba(236, 72, 153, 0.45)) !important;
  }

  .ino-badge-floating {
    padding: 5px 10px !important;
    font-size: 10px !important;
  }
  .ino-badge-floating.top-left {
    top: 6px !important;
    left: -4px !important;
  }
  .ino-badge-floating.bottom-right {
    bottom: 6px !important;
    right: -4px !important;
  }

  .ino-hero-copy {
    gap: 8px !important;
  }

  .ino-rating-proof {
    gap: 6px !important;
    margin-bottom: 2px !important;
  }

  .ino-stars-svg-row svg {
    width: 13px !important;
    height: 13px !important;
  }

  .ino-rating-text {
    font-size: 11.5px !important;
  }

  .ino-verified-pill {
    font-size: 8.5px !important;
    padding: 2px 6px !important;
  }

  .ino-hero-headline {
    font-size: 21px !important;
    line-height: 1.22 !important;
    letter-spacing: -0.3px !important;
    margin: 4px 0 !important;
  }

  .ino-hero-subheadline {
    font-size: 12.5px !important;
    line-height: 1.45 !important;
    color: #CBD5E1 !important;
    display: -webkit-box !important;
    -webkit-line-clamp: 2 !important;
    -webkit-box-orient: vertical !important;
    overflow: hidden !important;
    margin: 0 0 8px !important;
  }

  .ino-offer-launch-box {
    padding: 10px 14px !important;
    margin-top: 6px !important;
    border-radius: 12px !important;
  }

  .ino-price-current {
    font-size: 24px !important;
  }

  .ino-price-old {
    font-size: 14px !important;
  }

  .ino-discount-tag {
    font-size: 10px !important;
    padding: 2px 6px !important;
  }

  .ino-offer-meta-row {
    margin-top: 5px !important;
    font-size: 10.5px !important;
    gap: 10px !important;
  }

  .ino-btn-cta-master {
    padding: 14px 18px !important;
    font-size: 15px !important;
    margin-top: 10px !important;
    border-radius: 12px !important;
  }

  .ino-trust-bar-section {
    padding: 32px 16px !important;
    margin-top: 20px !important;
  }

  .ino-trust-bar-grid {
    grid-template-columns: repeat(2, 1fr) !important;
    gap: 10px !important;
  }

  .ino-trust-badge-card {
    flex-direction: column !important;
    align-items: center !important;
    text-align: center !important;
    padding: 14px 10px !important;
    gap: 6px !important;
    background: rgba(255, 255, 255, 0.03) !important;
    border: 1px solid rgba(244, 114, 182, 0.12) !important;
    border-radius: 12px !important;
  }

  .ino-trust-badge-icon {
    width: 36px !important;
    height: 36px !important;
    margin: 0 auto !important;
  }

  .ino-trust-badge-card strong {
    font-size: 11.5px !important;
    line-height: 1.2 !important;
    margin-bottom: 2px !important;
  }

  .ino-trust-badge-card span {
    font-size: 9.5px !important;
    line-height: 1.25 !important;
    color: #94A3B8 !important;
  }

  .ino-ingredients-grid {
    grid-template-columns: 1fr !important;
  }

  .ino-section-title {
    font-size: 21px !important;
  }

  .ino-form-row-2 {
    grid-template-columns: 1fr !important;
  }

  .ino-sticky-bar {
    display: flex !important;
  }
}
'''

with open('shopify-theme/assets/landing-inositol.css', 'w', encoding='utf-8') as f:
    f.write(css_content.strip() + '\n')

with open('assets/landing-inositol.css', 'w', encoding='utf-8') as f:
    f.write(css_content.strip() + '\n')

print('landing-inositol.css created successfully!')

