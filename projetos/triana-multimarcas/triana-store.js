/* Triana · camada de dados da DEMONSTRAÇÃO
   Tudo fica no navegador (localStorage + IndexedDB), só para mostrar o fluxo.
   Na versão real, estas mesmas funções passam a falar com um banco de dados na nuvem. */
(function () {
  'use strict';
  var ROOT = new URL('.', document.currentScript.src).href;
  var KEY = 'triana.demo.v2';
  var listeners = [];

  var CATS = [
    { id: 'ternos', nome: 'Ternos e blazers' },
    { id: 'camisas', nome: 'Camisas' },
    { id: 'polos', nome: 'Polos e camisetas' },
    { id: 'calcas', nome: 'Calças e jeans' },
    { id: 'bermudas', nome: 'Bermudas' },
    { id: 'acessorios', nome: 'Acessórios' }
  ];
  var DEFAULT_GRADES = {
    letras: { nome: 'Letras (PP ao XG)', tams: ['PP', 'P', 'M', 'G', 'GG', 'XG'] },
    terno: { nome: 'Terno e blazer (46 ao 56)', tams: ['46', '48', '50', '52', '54', '56'] },
    numeros: { nome: 'Calça e bermuda (38 ao 46)', tams: ['38', '40', '42', '44', '46'] },
    cinto: { nome: 'Cinto (90 ao 105)', tams: ['90', '95', '100', '105'] },
    calcado: { nome: 'Calçado (39 ao 44)', tams: ['39', '40', '41', '42', '43', '44'] },
    unico: { nome: 'Tamanho único', tams: ['Único'] }
  };
  var PAYS = ['Pix', 'Cartão', 'Dinheiro'];
  function defaultSettings() {
    return { grades: JSON.parse(JSON.stringify(DEFAULT_GRADES)), low: 3, showPrices: true, goal: 12000, whats: '5567996812903' };
  }

  /* ---------- dados de exemplo ---------- */
  function P(id, nome, cat, grade, fotos, preco, custo, rec, stock, desc) {
    return {
      id: id, nome: nome, cat: cat, grade: grade, desc: desc || '',
      fotos: fotos.map(function (f) { return 'fotos/produtos/' + f + '.webp'; }),
      preco: preco, custo: custo, mostrarPreco: true, visivel: true,
      received: rec, stock: stock, tams: Object.keys(rec)
    };
  }
  function seedProducts() {
    var L = function (a, b, c, d) { return { P: a, M: b, G: c, GG: d }; };
    var N = function (a, b, c, d, e) { return { '38': a, '40': b, '42': c, '44': d, '46': e }; };
    var B = function (a, b, c) { return { '40': a, '42': b, '44': c }; };
    var T = function (a, b, c, d) { return { '48': a, '50': b, '52': c, '54': d }; };
    var C = function (a, b, c, d) { return { '90': a, '95': b, '100': c, '105': d }; };
    var S = function (a, b, c, d, e) { return { '39': a, '40': b, '41': c, '42': d, '43': e }; };
    return [
      P('p01', 'Polo piquet lisa', 'polos', 'letras', ['polo-branca-verde', 'polos-dobradas'], 179.9, 92, L(4, 8, 8, 4), L(2, 3, 5, 3), 'Algodão piquet, em cores lisas.'),
      P('p02', 'Polo com friso verde-oliva', 'polos', 'letras', ['polo-friso-oliva', 'polo-friso-oliva-cabide', 'polo-oliva-arara'], 199.9, 104, L(3, 6, 6, 3), L(3, 2, 1, 3), 'Friso contrastante na gola e na manga.'),
      P('p03', 'Polo de malha bege', 'polos', 'letras', ['polo-bege-ferrugem', 'polo-bege-detalhe'], 189.9, 98, { M: 5, G: 5, GG: 3 }, { M: 0, G: 0, GG: 0 }, 'Malha macia, para o dia a dia.'),
      P('p04', 'Polo listrada ferrugem', 'polos', 'letras', ['polo-listrada-ferrugem', 'arara-ferrugem'], 219.9, 118, L(2, 5, 5, 2), L(1, 3, 4, 2), 'Listras em degradê na altura do peito.'),
      P('p05', 'Camiseta verde-musgo', 'polos', 'letras', ['camiseta-musgo', 'camiseta-musgo-marinho'], 119.9, 58, L(3, 6, 6, 3), L(3, 4, 2, 3), 'Camiseta lisa de algodão.'),
      P('p06', 'Camiseta terracota', 'polos', 'letras', ['camiseta-terracota'], 119.9, 58, { M: 4, G: 4, GG: 2 }, { M: 1, G: 2, GG: 2 }, 'Camiseta lisa de algodão.'),
      P('p07', 'Camiseta branca básica', 'polos', 'letras', ['camiseta-branca', 'camiseta-branca-jeans'], 99.9, 46, L(4, 8, 8, 4), L(4, 6, 3, 4), 'A básica que combina com tudo.'),
      P('p08', 'Blazer verde-água', 'ternos', 'terno', ['blazers-arara'], 649.9, 340, T(1, 2, 2, 1), T(0, 1, 2, 1), 'Blazer para trabalho e eventos.'),
      P('p09', 'Terno cinza com colete', 'ternos', 'terno', ['terno-cinza-colete'], 1190, 620, { '48': 1, '50': 2, '52': 2 }, { '48': 1, '50': 1, '52': 2 }, 'Conjunto com paletó, colete e calça.'),
      P('p10', 'Blazer azul-royal', 'ternos', 'terno', ['blazer-azul'], 699.9, 360, T(1, 2, 2, 1), T(1, 1, 1, 1), 'Corte clássico, em azul.'),
      P('p11', 'Blazer de linho bege', 'ternos', 'terno', ['blazer-linho-bege'], 749.9, 390, { '50': 2, '52': 2 }, { '50': 0, '52': 1 }, 'Leve, para dias quentes e eventos ao ar livre.'),
      P('p12', 'Camisa social verde-água', 'camisas', 'letras', ['camisa-verde-agua'], 229.9, 118, L(2, 5, 5, 2), L(2, 3, 3, 2), 'Camisa social de manga longa.'),
      P('p13', 'Camisa de linho rosa', 'camisas', 'letras', ['linho-rosa-calca', 'linho-rosa-arara', 'linho-arara'], 239.9, 125, L(2, 4, 4, 2), L(1, 2, 2, 2), 'Linho leve, em tons suaves.'),
      P('p14', 'Camisa de linho branca', 'camisas', 'letras', ['camisa-linho-branca'], 259.9, 135, { M: 4, G: 4, GG: 2 }, { M: 2, G: 3, GG: 2 }, 'Linho com bolso, para o casual elegante.'),
      P('p15', 'Camisa jeans leve', 'camisas', 'letras', ['camisa-jeans', 'jeans-arara'], 249.9, 130, L(2, 4, 4, 2), L(2, 3, 2, 2), 'Jeans fino, de manga longa.'),
      P('p16', 'Calça jeans', 'calcas', 'numeros', ['calca-jeans', 'jeans-arara-2'], 289.9, 150, N(2, 4, 5, 4, 2), N(2, 2, 3, 3, 2), 'Jeans com lavagem clara.'),
      P('p17', 'Bermuda de linho cru', 'bermudas', 'numeros', ['bermuda-linho-cru'], 199.9, 98, B(2, 3, 3), B(2, 2, 2), 'Cós com cordão.'),
      P('p18', 'Bermuda de sarja off-white', 'bermudas', 'numeros', ['bermuda-sarja'], 209.9, 105, B(3, 4, 3), B(1, 2, 3), 'Sarja com caimento reto.'),
      P('p19', 'Bermuda de linho caramelo', 'bermudas', 'numeros', ['bermuda-caramelo'], 199.9, 98, B(2, 3, 2), B(2, 1, 2), 'Cós com cordão.'),
      P('p20', 'Cinto de lona e couro', 'acessorios', 'cinto', ['cintos'], 149.9, 70, C(3, 4, 4, 3), C(2, 2, 3, 3), 'Vários tons, fivela metálica.'),
      P('p21', 'Chinelo slide preto', 'acessorios', 'calcado', ['chinelo-preto'], 129.9, 62, S(2, 3, 3, 4, 3), S(2, 2, 1, 3, 3), 'Solado macio.'),
      P('p22', 'Chinelo slide areia', 'acessorios', 'calcado', ['chinelo-areia'], 129.9, 62, S(2, 3, 3, 4, 3), S(1, 2, 2, 2, 3), 'Solado macio.')
    ];
  }
  function rng(seed) {
    return function () {
      seed |= 0; seed = seed + 0x6D2B79F5 | 0;
      var t = Math.imul(seed ^ seed >>> 15, 1 | seed);
      t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t;
      return ((t ^ t >>> 14) >>> 0) / 4294967296;
    };
  }
  function seed() {
    var r = rng(2006), now = Date.now(), DAY = 864e5, products = seedProducts(), sales = [], events = [], n = 0, i, k;
    products.forEach(function (p) {
      Object.keys(p.received).forEach(function (s) {
        var sold = p.received[s] - (p.stock[s] || 0);
        for (i = 0; i < sold; i++) {
          var d = Math.floor(Math.pow(r(), 1.5) * 90), t = now - d * DAY - Math.floor((9 + r() * 9) * 36e5) + (now % DAY);
          if (t > now) t = now - 36e5;
          var disc = r() < 0.18 ? 0.9 : 1;
          sales.push({ id: 's' + (++n), ts: t, pid: p.id, size: s, qty: 1, price: Math.round(p.preco * disc * 10) / 10, cost: p.custo, pay: PAYS[Math.floor(r() * 3)] });
        }
      });
    });
    sales.sort(function (a, b) { return a.ts - b.ts; });
    var weights = products.map(function (p) { return 1 + (p.received.M || p.received['50'] || 3) * r(); });
    var wsum = weights.reduce(function (a, b) { return a + b; }, 0);
    function pick() { var x = r() * wsum, j = 0; while (x > weights[j]) { x -= weights[j]; j++; } return products[Math.min(j, products.length - 1)].id; }
    var srcs = [['instagram', 52], ['google', 24], ['direto', 17], ['indicacao', 7]];
    function src() { var x = r() * 100, a = 0; for (var j = 0; j < srcs.length; j++) { a += srcs[j][1]; if (x < a) return srcs[j][0]; } return 'direto'; }
    for (var d = 89; d >= 0; d--) {
      var dow = new Date(now - d * DAY).getDay(), base = dow === 0 ? 10 : dow === 6 ? 30 : 38;
      var visits = Math.round(base * (0.7 + r() * 0.7));
      for (k = 0; k < visits; k++) events.push([now - d * DAY - Math.floor(r() * 12 * 36e5), 'visit', '', src()]);
      var views = Math.round(visits * 0.55);
      for (k = 0; k < views; k++) events.push([now - d * DAY - Math.floor(r() * 12 * 36e5), 'view', pick(), '']);
      var was = Math.round(visits * 0.13);
      for (k = 0; k < was; k++) events.push([now - d * DAY - Math.floor(r() * 12 * 36e5), 'wa', pick(), '']);
    }
    events.sort(function (a, b) { return a[0] - b[0]; });
    return { v: 2, products: products, sales: sales, events: events, seq: 1000, settings: defaultSettings() };
  }

  /* ---------- armazenamento ---------- */
  var state = null;
  function load() {
    if (state) return state;
    try { state = JSON.parse(localStorage.getItem(KEY)); } catch (e) { state = null; }
    if (!state || !state.products) { state = seed(); save(true); }
    if (!state.settings) state.settings = defaultSettings();
    state.products.forEach(function (p) { if (!p.tams) p.tams = (state.settings.grades[p.grade] || { tams: Object.keys(p.stock) }).tams.slice(); });
    return state;
  }
  function save(silent) {
    try { localStorage.setItem(KEY, JSON.stringify(state)); } catch (e) { console.warn('Armazenamento cheio', e); }
    if (!silent) listeners.forEach(function (f) { try { f(); } catch (e) { } });
  }
  window.addEventListener('storage', function (e) {
    if (e.key === KEY) { state = null; load(); listeners.forEach(function (f) { try { f(); } catch (x) { } }); }
  });

  /* ---------- imagens enviadas (IndexedDB) ---------- */
  var dbp = null, urlCache = {};
  function idb() {
    if (dbp) return dbp;
    dbp = new Promise(function (res, rej) {
      var q = indexedDB.open('triana-img', 1);
      q.onupgradeneeded = function () { q.result.createObjectStore('imgs'); };
      q.onsuccess = function () { res(q.result); };
      q.onerror = function () { rej(q.error); };
    });
    return dbp;
  }
  function storeImage(blob) {
    var id = 'idb:' + Date.now().toString(36) + Math.random().toString(36).slice(2, 6);
    return idb().then(function (db) {
      return new Promise(function (res, rej) {
        var tx = db.transaction('imgs', 'readwrite'); tx.objectStore('imgs').put(blob, id);
        tx.oncomplete = function () { res(id); }; tx.onerror = function () { rej(tx.error); };
      });
    });
  }
  function dropImage(ref) {
    if (ref.indexOf('idb:') !== 0) return Promise.resolve();
    return idb().then(function (db) { db.transaction('imgs', 'readwrite').objectStore('imgs').delete(ref); });
  }
  function imgUrl(ref) {
    if (!ref) return Promise.resolve('');
    if (ref.indexOf('idb:') !== 0) return Promise.resolve(/^(https?:|data:|blob:)/.test(ref) ? ref : ROOT + ref);
    if (urlCache[ref]) return Promise.resolve(urlCache[ref]);
    return idb().then(function (db) {
      return new Promise(function (res) {
        var q = db.transaction('imgs').objectStore('imgs').get(ref);
        q.onsuccess = function () { var u = q.result ? URL.createObjectURL(q.result) : ''; urlCache[ref] = u; res(u); };
        q.onerror = function () { res(''); };
      });
    });
  }
  /* reduz a foto do celular (muitas têm 5 a 10 MB) antes de guardar */
  function compress(file, max) {
    max = max || 1100;
    return new Promise(function (res, rej) {
      var img = new Image(), u = URL.createObjectURL(file);
      img.onload = function () {
        var s = Math.min(1, max / Math.max(img.width, img.height)), c = document.createElement('canvas');
        c.width = Math.round(img.width * s); c.height = Math.round(img.height * s);
        c.getContext('2d').drawImage(img, 0, 0, c.width, c.height);
        URL.revokeObjectURL(u);
        c.toBlob(function (b) { b ? res({ blob: b, from: file.size, to: b.size }) : rej(new Error('Falha ao reduzir a foto')); }, 'image/jpeg', 0.82);
      };
      img.onerror = function () { rej(new Error('Arquivo de imagem inválido')); };
      img.src = u;
    });
  }

  /* ---------- regras ---------- */
  function totalStock(p) { return Object.keys(p.stock).reduce(function (a, s) { return a + (p.stock[s] || 0); }, 0); }
  function totalReceived(p) { return Object.keys(p.received).reduce(function (a, s) { return a + (p.received[s] || 0); }, 0); }
  function getProduct(id) { return load().products.filter(function (p) { return p.id === id; })[0]; }
  function newId(pre) { var s = load(); s.seq++; return pre + s.seq; }

  function saveProduct(p) {
    var s = load(), i = s.products.findIndex(function (x) { return x.id === p.id; });
    if (i < 0) s.products.unshift(p); else s.products[i] = p;
    save();
  }
  function removeProduct(id) {
    var s = load(), p = getProduct(id);
    if (p) p.fotos.forEach(dropImage);
    s.products = s.products.filter(function (x) { return x.id !== id; });
    save();
  }
  /* muda o estoque de um tamanho sem mexer no que já foi vendido */
  function setStock(p, size, qty) {
    var sold = (p.received[size] || 0) - (p.stock[size] || 0);
    p.stock[size] = qty; p.received[size] = qty + Math.max(0, sold);
  }
  function addSale(o) {
    var p = getProduct(o.pid), s = load();
    if (!p) throw new Error('Peça não encontrada');
    if ((p.stock[o.size] || 0) < o.qty) throw new Error('Só há ' + (p.stock[o.size] || 0) + ' no tamanho ' + o.size);
    p.stock[o.size] -= o.qty;
    var sale = { id: newId('s'), ts: Date.now(), pid: p.id, size: o.size, qty: o.qty, price: o.price, cost: p.custo, pay: o.pay };
    s.sales.push(sale); save(); return sale;
  }
  function undoSale(id) {
    var s = load(), sale = s.sales.filter(function (x) { return x.id === id; })[0];
    if (!sale) return;
    var p = getProduct(sale.pid);
    if (p) p.stock[sale.size] = (p.stock[sale.size] || 0) + sale.qty;
    s.sales = s.sales.filter(function (x) { return x.id !== id; }); save();
  }
  function track(type, pid, src) {
    var s = load(); s.events.push([Date.now(), type, pid || '', src || '']);
    if (s.events.length > 15000) s.events.splice(0, s.events.length - 15000);
    save(true);
  }
  function settings() { return load().settings; }
  function saveSettings(patch) { var st = load().settings; Object.keys(patch).forEach(function (k) { st[k] = patch[k]; }); save(); }
  function tams(p) { return (p.tams && p.tams.length) ? p.tams : (load().settings.grades[p.grade] || { tams: Object.keys(p.stock) }).tams; }
  function reset() { state = seed(); save(); }
  function brl(v) { return (v || 0).toLocaleString('pt-BR', { style: 'currency', currency: 'BRL' }); }

  window.Triana = {
    ROOT: ROOT, CATS: CATS, PAYS: PAYS,
    get GRADES() { return load().settings.grades; },
    settings: settings, saveSettings: saveSettings, tams: tams,
    load: load, products: function () { return load().products; }, sales: function () { return load().sales; }, events: function () { return load().events; },
    getProduct: getProduct, saveProduct: saveProduct, removeProduct: removeProduct, newId: newId,
    setStock: setStock, totalStock: totalStock, totalReceived: totalReceived,
    addSale: addSale, undoSale: undoSale, track: track, reset: reset,
    imgUrl: imgUrl, storeImage: storeImage, dropImage: dropImage, compress: compress, brl: brl,
    onChange: function (f) { listeners.push(f); }, save: save,
    catName: function (id) { var c = CATS.filter(function (x) { return x.id === id; })[0]; return c ? c.nome : ''; }
  };
})();
