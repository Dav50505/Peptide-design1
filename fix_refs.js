const fs = require('fs');
const dataPath = './src/data/products.json';
const rawData = fs.readFileSync(dataPath, 'utf8');
const products = JSON.parse(rawData);

const pt141 = products.find(p => p.slug === 'pt-141-10mg');
if (pt141) {
  const refs = JSON.parse(pt141.references);
  refs.forEach(r => {
    if (r.url === 'View Source') {
      r.url = '/references';
    }
  });
  pt141.references = JSON.stringify(refs);
  fs.writeFileSync(dataPath, JSON.stringify(products, null, 2));
  console.log('Fixed reference URLs in products.json');
} else {
  console.log('PT-141 not found');
}
