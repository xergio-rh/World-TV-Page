const fs = require('fs');
const html = fs.readFileSync('/home/camper/.gemini/antigravity/brain/ed696706-93ca-4d5a-8306-c9119ddfef80/scratch/blueline_live.html', 'utf8');

// Check forms
const formMatches = html.match(/<form[\s\S]*?<\/form>/gi) || [];
console.log('Total forms:', formMatches.length);
formMatches.forEach((f, i) => console.log(`Form ${i}:`, f.slice(0, 400)));

// Check buttons and their onclick or data attributes
const buttons = html.match(/<button[\s\S]*?<\/button>/gi) || [];
console.log('Total buttons:', buttons.length);
buttons.slice(0, 15).forEach((b, i) => console.log(`Btn ${i}:`, b.slice(0, 200)));

// Check modals
const modals = html.match(/class="[^"]*(modal|dialog|drawer|popup|overlay)[^"]*"/gi) || [];
console.log('Modal classes found:', modals);

// Check scripts tags
const scripts = html.match(/<script[^>]*>([\s\S]*?)<\/script>/gi) || [];
console.log('Script tags count:', scripts.length);
scripts.forEach((s, i) => {
  if (s.includes('function') || s.includes('click') || s.includes('fetch')) {
    console.log(`Script ${i} length: ${s.length}, preview: ${s.slice(0, 300).replace(/\n/g, ' ')}`);
  }
});

