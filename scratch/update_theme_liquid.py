with open('layout/theme.liquid', 'r', encoding='utf-8') as f:
    theme_content = f.read()

# 1. Update checkout return script
old_script = """  <script>
    (function() {
      try {
        var ref = document.referrer || '';
        var lastLanding = sessionStorage.getItem('wtv_checkout_source') || localStorage.getItem('wtv_checkout_source');
        var checkoutTime = parseInt(sessionStorage.getItem('wtv_checkout_time') || localStorage.getItem('wtv_checkout_time') || '0', 10);
        var isFromCheckout = (ref.indexOf('/checkouts/') !== -1) || (ref.indexOf('shopify.com') !== -1) || (Date.now() - checkoutTime < 1800000);
        if (isFromCheckout && lastLanding && window.location.pathname === '/') {
          sessionStorage.removeItem('wtv_checkout_source');
          localStorage.removeItem('wtv_checkout_source');
          sessionStorage.removeItem('wtv_checkout_time');
          localStorage.removeItem('wtv_checkout_time');
          window.location.replace(lastLanding);
        }
      } catch (e) {}
    })();
  </script>"""

new_script = """  <script>
    (function() {
      try {
        var path = (window.location.pathname || '').replace(/\\/+$/, '') || '/';
        var isHome = (path === '/' || path === '/index.html' || path === '');
        if (isHome) {
          var returnUrl = localStorage.getItem('wtv_landing_return') || sessionStorage.getItem('wtv_landing_return') || localStorage.getItem('wtv_checkout_source') || sessionStorage.getItem('wtv_checkout_source');
          var inCheckout = localStorage.getItem('wtv_in_checkout') || sessionStorage.getItem('wtv_in_checkout');
          var cookies = document.cookie || '';
          if (!returnUrl && cookies.indexOf('wtv_landing_return=') !== -1) {
            var m = cookies.match(/wtv_landing_return=([^;]+)/);
            if (m) returnUrl = decodeURIComponent(m[1]);
          }
          if (!inCheckout && cookies.indexOf('wtv_in_checkout=true') !== -1) {
            inCheckout = 'true';
          }
          var ref = document.referrer || '';
          var checkoutTime = parseInt(localStorage.getItem('wtv_checkout_time') || sessionStorage.getItem('wtv_checkout_time') || '0', 10);
          var timeDiff = Date.now() - checkoutTime;
          var fromCheckout = (ref.indexOf('/checkouts') !== -1) || (ref.indexOf('/cart') !== -1) || (ref.indexOf('shopify.com') !== -1) || inCheckout === 'true' || (checkoutTime > 0 && timeDiff < 7200000);
          if (fromCheckout && returnUrl) {
            localStorage.removeItem('wtv_in_checkout');
            sessionStorage.removeItem('wtv_in_checkout');
            localStorage.removeItem('wtv_checkout_time');
            sessionStorage.removeItem('wtv_checkout_time');
            document.cookie = 'wtv_in_checkout=; path=/; max-age=0';
            document.cookie = 'wtv_landing_return=; path=/; max-age=0';
            window.location.replace(returnUrl);
          }
        }
      } catch (e) {}
    })();
  </script>"""

if old_script in theme_content:
    theme_content = theme_content.replace(old_script, new_script, 1)
    print("Replaced checkout script in theme.liquid!")
else:
    print("Could not find exact old_script, attempting regex replacement...")
    import re
    theme_content = re.sub(
        r'<script>\s*\(function\(\)\s*\{\s*try\s*\{\s*var ref = document\.referrer.*?window\.location\.replace\(lastLanding\);.*?<\/script>',
        new_script.strip(),
        theme_content,
        flags=re.DOTALL
    )
    print("Regex replaced checkout script!")

# 2. Add font overrides before </style> around line 370
font_css = """
      /* Override de fuentes para Landing Colasteel: Plus Jakarta Sans e Inter exclusivamente */
      body.is-landing-colasteel,
      body.is-landing-colasteel *,
      #landingColasteel,
      #landingColasteel *,
      #csStickyBar,
      #csStickyBar *,
      #csOrderModal,
      #csOrderModal * {
        font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif !important;
      }
      body.is-landing-colasteel p,
      #landingColasteel p,
      #landingColasteel li,
      #landingColasteel span.text-muted-foreground,
      #landingColasteel span.text-on-dark-muted,
      #csOrderModal p,
      #csOrderModal span.text-xs {
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif !important;
      }
      body.is-landing-colasteel h1,
      body.is-landing-colasteel h2,
      body.is-landing-colasteel h3,
      body.is-landing-colasteel h4,
      body.is-landing-colasteel button,
      #landingColasteel h1,
      #landingColasteel h2,
      #landingColasteel h3,
      #landingColasteel h4,
      #landingColasteel button,
      #csStickyBar button,
      #csOrderModal button {
        font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif !important;
      }
    {% endif %}"""

if '{% endif %}\n  </style>' in theme_content:
    theme_content = theme_content.replace('{% endif %}\n  </style>', font_css + '\n  </style>', 1)
    print("Injected font css before </style> in theme.liquid!")
else:
    print("Could not find exact {% endif %}\\n  </style>")

with open('layout/theme.liquid', 'w', encoding='utf-8') as f:
    f.write(theme_content)

print("Saved layout/theme.liquid successfully!")

