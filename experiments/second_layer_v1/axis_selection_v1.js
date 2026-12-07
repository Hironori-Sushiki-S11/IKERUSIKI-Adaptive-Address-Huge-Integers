// AA second layer, first edition. Run with Node.js: node axis_selection_v1.js
// A successful observation excludes one vertical candidate and some centers.
// Each row is generated from a single integer. No factor labels are supplied.
const axes = [3n, 7n, 11n, 19n, 23n, 31n];
const expansion = [37n, 41n, 43n, 47n, 53n, 59n, 61n, 67n];
const residues = new Map([...axes, ...expansion].map(axis => {
  const squares = new Set();
  for (let x = 0n; x < axis; x++) squares.add(x*x % axis);
  return [axis, squares];
}));

function isqrt(n) {
  if (n < 2n) return n;
  let x = 1n << BigInt(Math.ceil(n.toString(2).length / 2));
  for (;;) {
    const y = (x + n/x) >> 1n;
    if (y >= x) return x;
    x = y;
  }
}

function inputs(bits, initialSeed, count) {
  let seed = initialSeed;
  return Array.from({length: count}, () => {
    let n = 0n;
    for (let j = 0; j < bits / 32; j++) {
      seed = (Math.imul(seed, 1664525) + 1013904223) >>> 0;
      n = (n << 32n) | BigInt(seed);
    }
    return n | (1n << BigInt(bits-1)) | 1n;
  });
}

function select(n) {
  const root = isqrt(n);
  const a = root*root === n ? root : root+1n;
  const gap = a*a-n;
  function observe(axis) {
    const squares = residues.get(axis);
    if (n % axis === 0n || squares.has(gap % axis)) return null;
    const excluded = [];
    for (let j = 0n; j < 32n; j++) {
      if (!squares.has((gap + 2n*a*j + j*j) % axis)) excluded.push(Number(j));
    }
    return {axis: Number(axis), excluded};
  }
  function best(pool) {
    return pool.map(observe).filter(Boolean).sort((x,y) =>
      y.excluded.length-x.excluded.length || x.axis-y.axis)[0] || null;
  }
  const oldAxis = axes.find(axis => (gap+1n) % axis === 0n);
  const old = oldAxis === undefined ? null : observe(oldAxis);
  const reuse = old || best(axes);
  const expanded = old || best(expansion);
  // Separate comparisons: re-read the same axes vs. extend the pool.
  for (const observation of [old, reuse, expanded].filter(Boolean)) {
    for (const j of observation.excluded) {
      const x = a+BigInt(j);
      const value = x*x-n;
      const t = isqrt(value);
      if (t*t === value) throw Error("Valid center excluded");
    }
  }
  return {old, reuse, expanded};
}

function experiment(bits, seed) {
  const rows = inputs(bits, seed, 16).map(select);
  const counts = {};
  for (const key of ["old","reuse","expanded"]) counts[key] = rows.filter(r=>r[key]).length;
  return {bits, seed, counts, rows};
}
// Prespecified development replay and larger, separate-seed comparison.
// LCG fixtures are deterministic; each seed has only 32 bits of state.
for (const [bits, seed] of [[4096,427],[65536,20261207]]) {
  console.log(JSON.stringify(experiment(bits,seed)));
}
