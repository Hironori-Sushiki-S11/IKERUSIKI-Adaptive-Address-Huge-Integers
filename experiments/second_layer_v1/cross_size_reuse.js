// Cross-size reuse. The reference functions below are copied from axis_selection_v1.js at d475c482.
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


const maskCache = new Map();

function cachedSelect(n, bits, stats) {
  const root = isqrt(n);
  const center = root*root === n ? root : root+1n;
  const gap = center*center-n;
  function observe(axis) {
    const remainder = n % axis;
    const key = axis + "/" + remainder;
    let entry = maskCache.get(key);
    if (!entry) {
      const squares = residues.get(axis);
      const mask = Array.from({length: Number(axis)}, (_, x) =>
        !squares.has((BigInt(x*x) + axis - remainder) % axis));
      entry = {bits, mask};
      maskCache.set(key, entry);
      stats.created++;
    } else if (entry.bits < bits) {
      stats.crossSizeLookups++;
    }
    const offset = Number(center % axis);
    if (remainder === 0n || !entry.mask[offset]) return null;
    const excluded = [];
    for (let j = 0; j < 32; j++) {
      if (entry.mask[(offset+j) % Number(axis)]) excluded.push(j);
    }
    return {axis: Number(axis), excluded};
  }
  function best(pool) {
    return pool.map(observe).filter(Boolean).sort((x,y) =>
      y.excluded.length-x.excluded.length || x.axis-y.axis)[0] || null;
  }
  const axis = axes.find(b => (gap+1n) % b === 0n);
  const old = axis === undefined ? null : observe(axis);
  return {old, reuse: old || best(axes), expanded: old || best(expansion)};
}

for (const bits of [8192,32768,131072,262144]) {
  const stats = {bits, old: 0, reuse: 0, expanded: 0, created: 0, crossSizeLookups: 0};
  for (const n of inputs(bits, 20261208+bits, 4)) {
    const cached = cachedSelect(n, bits, stats);
    const reference = select(n);
    if (JSON.stringify(cached) !== JSON.stringify(reference)) {
      throw Error("Axis or excluded offsets differ at " + bits + " bits");
    }
    for (const name of ["old","reuse","expanded"]) if (cached[name]) stats[name]++;
  }
  console.log(JSON.stringify(stats));
}
