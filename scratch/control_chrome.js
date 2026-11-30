const fs = require('fs');

async function main() {
  const tabsRes = await fetch('http://127.0.0.1:9222/json/list');
  const tabs = await tabsRes.json();
  const pageTab = tabs.find(t => t.type === 'page' && t.url.includes('worldtv.com.co'));
  
  if (!pageTab) {
    console.error('No se encontró la pestaña de worldtv');
    process.exit(1);
  }

  console.log('Conectando a:', pageTab.title, pageTab.webSocketDebuggerUrl);
  const ws = new WebSocket(pageTab.webSocketDebuggerUrl);

  let idCounter = 1;
  const pending = new Map();

  function send(method, params = {}) {
    return new Promise((resolve, reject) => {
      const id = idCounter++;
      pending.set(id, { resolve, reject });
      ws.send(JSON.stringify({ id, method, params }));
    });
  }

  ws.onmessage = (event) => {
    const data = JSON.parse(event.data);
    if (data.id && pending.has(data.id)) {
      const { resolve, reject } = pending.get(data.id);
      pending.delete(data.id);
      if (data.error) reject(data.error);
      else resolve(data.result);
    }
  };

  ws.onopen = async () => {
    console.log('WebSocket conectado a Chrome en vivo!');
    try {
      await send('Page.enable');
      await send('Runtime.enable');
      await send('DOM.enable');

      // 1. Recargar la página sin caché
      console.log('1. Recargando página en vivo...');
      await send('Page.reload', { ignoreCache: true });
      await new Promise(r => setTimeout(r, 4000));

      // 2. Abrir el modal de compra
      console.log('2. Abriendo modal en vivo...');
      await send('Runtime.evaluate', {
        expression: 'window.openOrderModal(2);'
      });
      await new Promise(r => setTimeout(r, 1000));

      // 3. Captura del modal abierto
      console.log('3. Capturando screenshot del modal...');
      const modalShot = await send('Page.captureScreenshot', { format: 'png' });
      fs.writeFileSync('/home/camper/.gemini/antigravity/brain/6f726668-77be-4e74-be0e-9898874ac60c/modal_centered_verification.png', Buffer.from(modalShot.data, 'base64'));
      console.log('Screenshot del modal guardado!');

      // 4. Cerrar modal y hacer scroll a la sección de kits
      console.log('4. Cerrando modal y haciendo scroll a la sección de paquetes...');
      await send('Runtime.evaluate', {
        expression: `
          window.closeOrderModal();
          const el = document.getElementById('seccion-paquetes');
          if (el) el.scrollIntoView({ behavior: 'smooth', block: 'center' });
        `
      });
      await new Promise(r => setTimeout(r, 1500));

      // 5. Captura de la sección de paquetes
      console.log('5. Capturando screenshot de la sección de paquetes...');
      const kitsShot = await send('Page.captureScreenshot', { format: 'png' });
      fs.writeFileSync('/home/camper/.gemini/antigravity/brain/6f726668-77be-4e74-be0e-9898874ac60c/kits_section_verification.png', Buffer.from(kitsShot.data, 'base64'));
      console.log('Screenshot de paquetes guardado!');

      console.log('TODO COMPLETADO EXITOSAMENTE');
      process.exit(0);
    } catch (err) {
      console.error('Error durante la automatización:', err);
      process.exit(1);
    }
  };

  ws.onerror = (e) => {
    console.error('WebSocket error:', e);
  };
}

main();

