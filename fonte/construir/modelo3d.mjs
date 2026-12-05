// Cria um pavilhão simples (base, quatro colunas e telhado) em glTF binário. Licença: CC BY-SA 4.0 (modelo) / MIT (código).
import { Document, NodeIO } from '/home/claude/webxr/_npm/node_modules/@gltf-transform/core/dist/index.js';
const doc = new Document();
const buf = doc.createBuffer();
const cena = doc.createScene('Pavilhao');
function material(nome, rgb) { return doc.createMaterial(nome).setBaseColorFactor([...rgb, 1]).setRoughnessFactor(0.8).setMetallicFactor(0); }
function malha(nome, pos, nor, idx, mat) {
  const prim = doc.createPrimitive()
    .setAttribute('POSITION', doc.createAccessor().setType('VEC3').setArray(new Float32Array(pos)).setBuffer(buf))
    .setAttribute('NORMAL', doc.createAccessor().setType('VEC3').setArray(new Float32Array(nor)).setBuffer(buf))
    .setIndices(doc.createAccessor().setType('SCALAR').setArray(new Uint16Array(idx)).setBuffer(buf))
    .setMaterial(mat);
  return doc.createMesh(nome).addPrimitive(prim);
}
function caixa(w, h, d) {
  const x = w / 2, y = h / 2, z = d / 2, pos = [], nor = [], idx = [];
  const faces = [[[1,0,0],[[x,-y,-z],[x,y,-z],[x,y,z],[x,-y,z]]],[[-1,0,0],[[-x,-y,z],[-x,y,z],[-x,y,-z],[-x,-y,-z]]],
    [[0,1,0],[[-x,y,-z],[-x,y,z],[x,y,z],[x,y,-z]]],[[0,-1,0],[[-x,-y,z],[-x,-y,-z],[x,-y,-z],[x,-y,z]]],
    [[0,0,1],[[-x,-y,z],[x,-y,z],[x,y,z],[-x,y,z]]],[[0,0,-1],[[x,-y,-z],[-x,-y,-z],[-x,y,-z],[x,y,-z]]]];
  for (const [n, vs] of faces) { const b = pos.length / 3; for (const v of vs) { pos.push(...v); nor.push(...n); } idx.push(b, b + 1, b + 2, b, b + 2, b + 3); }
  return [pos, nor, idx];
}
function piramide(w, h) {
  const x = w / 2, pos = [], nor = [], idx = [];
  const topo = [0, h, 0], base = [[-x, 0, x], [x, 0, x], [x, 0, -x], [-x, 0, -x]];
  for (let k = 0; k < 4; k++) {
    const a = base[k], b = base[(k + 1) % 4];
    const u = [b[0] - a[0], b[1] - a[1], b[2] - a[2]], v = [topo[0] - a[0], topo[1] - a[1], topo[2] - a[2]];
    let n = [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]];
    const l = Math.hypot(...n); n = n.map(c => c / l);
    const i = pos.length / 3; pos.push(...a, ...b, ...topo); nor.push(...n, ...n, ...n); idx.push(i, i + 1, i + 2);
  }
  return [pos, nor, idx];
}
const pedra = material('Pedra', [0.86, 0.82, 0.74]), telha = material('Telha', [0.78, 0.32, 0.2]), azul = material('Azulejo', [0.16, 0.24, 0.52]);
const raiz = doc.createNode('Pavilhao');
cena.addChild(raiz);
function poe(nome, geo, mat, t) { const n = doc.createNode(nome).setMesh(malha(nome, ...geo, mat)).setTranslation(t); raiz.addChild(n); }
poe('Base', caixa(1, 0.1, 1), pedra, [0, 0.05, 0]);
poe('Degrau', caixa(0.8, 0.06, 0.8), azul, [0, 0.13, 0]);
for (const [i, [x, z]] of [[-0.32, -0.32], [0.32, -0.32], [0.32, 0.32], [-0.32, 0.32]].entries()) poe('Coluna' + (i + 1), caixa(0.09, 0.55, 0.09), pedra, [x, 0.435, z]);
poe('Arquitrave', caixa(0.86, 0.08, 0.86), azul, [0, 0.75, 0]);
poe('Telhado', piramide(0.9, 0.38), telha, [0, 0.79, 0]);
await new NodeIO().write(process.argv[2], doc);
console.log('modelo escrito');
