// A longer picture of one classical statement (Flandrin, Fournier and Germa 1983, as quoted in the survey literature):
// on a path, every node can be given every number in a graceful labelling, except in five cases:
// 3 nodes, the middle node, number 1; 5 nodes, the middle node, number 2; 7 nodes, the 2nd, 4th or 6th node, number 3.
// (Numbers run from 0 to n-1.) check() tries every graceful labelling of every path of 3 to 12 nodes and the script
// refuses to draw if the impossible cases are not exactly those five.
//   figures/path_grid.gif   48 s  paths of 3 to 10 nodes, six seconds each. A table of node against number fills in cell
//                                 by cell; for each cell the left side shows a graceful labelling that does it, as a
//                                 chain and as a linear diagram. Impossible cells are red. Finished tables collect below.
//   figures/path_grid.png         the finished tables for 3 to 12 nodes, side by side
// Run: node src/figs/path_grid.js      (needs playwright with chromium, and ffmpeg)
const { chromium } = require("playwright");
const { execFileSync } = require("child_process");
const fs = require("fs"), os = require("os"), path = require("path");

const NMAX = 12, NLOOP = 10;
function check() {                                    // every graceful labelling of the path of n nodes
  const bad = {}, found = {};
  for (let n = 3; n <= NMAX; n++) { const got = new Map(), p = [], used = Array(n).fill(false), lens = Array(n).fill(false);
    (function rec(i) { if (i === n) { p.forEach((k, v) => { const key = v + "," + k; if (!got.has(key)) got.set(key, p.slice()); }); return; }
      for (let k = 0; k < n; k++) { if (used[k]) continue; const d = i ? Math.abs(k - p[i - 1]) : 0; if (i && lens[d]) continue;
        used[k] = true; if (i) lens[d] = true; p[i] = k; rec(i + 1); used[k] = false; if (i) lens[d] = false; } p.length = i; })(0);
    found[n] = got; bad[n] = []; for (let v = 0; v < n; v++) for (let k = 0; k < n; k++) if (!got.has(v + "," + k)) bad[n].push([v + 1, k]); }
  return { bad, found };
}
const { bad, found } = check();
console.log("impossible (node counted from 1, number):", JSON.stringify(bad));
for (let n = 3; n <= NMAX; n++) { const want = { 3: [[2, 1]], 5: [[3, 2]], 7: [[2, 3], [4, 3], [6, 3]] }[n] || [];
  if (JSON.stringify(bad[n]) !== JSON.stringify(want)) throw new Error("the exceptions are not the five in the statement, at n = " + n); }
const isBad = (n, v, k) => bad[n].some(q => q[0] === v + 1 && q[1] === k);

const W = 1200, H = 500, YEL = "#ffe98a", RED = "#d0021b";
const SENT = "On a path, every node can be given every number in a graceful labelling, except the five cases in red";

// the table of node (rows) against number (columns); done(v,k) says whether a cell is filled in yet
function table(x0, y0, s, n, done, cur, labels) {
  let h = "";
  for (let v = 0; v < n; v++) for (let k = 0; k < n; k++) { const x = x0 + k * s, y = y0 + v * s, on = done(v, k), red = isBad(n, v, k), here = cur && cur[0] === v && cur[1] === k;
    h += `<rect x="${x}" y="${y}" width="${s}" height="${s}" fill="${here && !red ? YEL : on ? (red ? RED : "#111") : "#fff"}" stroke="#bbb" stroke-width="${s > 8 ? 1 : 0.5}"/>`; }
  if (labels) { const fs2 = Math.min(15, s * 0.6);
    for (let k = 0; k < n; k++) h += `<text x="${x0 + (k + 0.5) * s}" y="${y0 - 7}" text-anchor="middle" font-size="${fs2}">${k}</text>`;
    for (let v = 0; v < n; v++) h += `<text x="${x0 - 8}" y="${y0 + (v + 0.5) * s + fs2 * 0.35}" text-anchor="end" font-size="${fs2}">${v + 1}</text>`;
    h += `<text x="${x0 + n * s / 2}" y="${y0 - 30}" text-anchor="middle" font-size="16">number</text>`;
    h += `<text transform="translate(${x0 - 34},${y0 + n * s / 2}) rotate(-90)" text-anchor="middle" font-size="16">node</text>`; }
  return h;
}
// left side: the path as a chain, and as a linear diagram; p = the labelling (or null for an impossible cell)
function left(n, v, k, p) {
  const d = Math.min(62, 470 / (n - 1)), x0 = 300 - (n - 1) / 2 * d, yc = 62, R = n > 8 ? 12 : 14, FS = n > 8 ? 15 : 17, LY = 392, col = p ? YEL : "none";
  let h = `<circle cx="${x0 + v * d}" cy="${yc}" r="${R + 7}" fill="${col}"/>`;
  for (let i = 0; i < n - 1; i++) { h += `<line x1="${x0 + i * d}" y1="${yc}" x2="${x0 + (i + 1) * d}" y2="${yc}" stroke="#111" stroke-width="2.2"/>`;
    if (p) h += `<text x="${x0 + (i + 0.5) * d}" y="${yc - 9}" text-anchor="middle" font-size="13" font-style="italic">${Math.abs(p[i] - p[i + 1])}</text>`; }
  for (let i = 0; i < n; i++) { const red = !p && i === v;
    h += `<circle cx="${x0 + i * d}" cy="${yc}" r="${R}" fill="#fff" stroke="${red ? RED : "#111"}" stroke-width="2"/>`;
    if (p || red) h += `<text x="${x0 + i * d}" y="${yc + FS * 0.34}" text-anchor="middle" font-size="${FS}" style="fill:${red ? RED : "#111"}">${p ? p[i] : k}</text>`; }
  h += `<line x1="${x0 - 30}" x2="${x0 + (n - 1) * d + 30}" y1="${LY}" y2="${LY}" stroke="#ccc" stroke-width="1.5"/>`;
  if (p) { h += `<circle cx="${x0 + k * d}" cy="${LY}" r="${R + 7}" fill="${YEL}"/>`;
    for (let i = 0; i < n - 1; i++) { const a = Math.min(p[i], p[i + 1]), b = Math.max(p[i], p[i + 1]), xa = x0 + a * d, xb = x0 + b * d, hh = 4 / 3 * (b - a) * d / 2;
      h += `<path d="M${xa} ${LY} C${xa} ${LY - hh} ${xb} ${LY - hh} ${xb} ${LY}" fill="none" stroke="#111" stroke-width="2.2"/>`; } }
  for (let s = 0; s < n; s++) h += `<circle cx="${x0 + s * d}" cy="${LY}" r="${R}" fill="#fff" stroke="#111" stroke-width="2"/><text x="${x0 + s * d}" y="${LY + FS * 0.34}" text-anchor="middle" font-size="${FS}">${s}</text>`;
  h += `<text x="300" y="440" text-anchor="middle" font-size="18">${p ? "" : `<tspan style="fill:${RED}">no graceful labelling gives node ${v + 1} the number ${k}</tspan>`}</text>`;
  return h;
}
const minis = upTo => { let h = "", x = 640; for (let n = 3; n <= upTo; n++) { const s = 4; h += table(x, 468 - n * s, s, n, () => true) + `<text x="${x + n * s / 2}" y="484" text-anchor="middle" font-size="12">${n}</text>`; x += n * s + 16; } return h; };
function frame(n, filled, cur) {                      // filled = number of cells done, in reading order
  const s = Math.min(34, 300 / n), tx = 900 - n * s / 2, ty = 70 + (300 - n * s) / 2 + 8, v = cur ? cur[0] : 0, k = cur ? cur[1] : 0;
  return left(n, v, k, cur ? (isBad(n, v, k) ? null : found[n].get(v + "," + k)) : found[n].get("0,0")).replace(cur ? "\u0000" : /<circle cx="[^"]*" cy="(62|392)" r="[^"]*" fill="#ffe98a"\/>/g, "") +
    table(tx, ty, s, n, (a, b) => a * n + b < filled, cur, true) + minis(n - 1) +
    `<text x="900" y="30" text-anchor="middle" font-size="18">Path of ${n} nodes</text>`;
}

(async () => {
  const TICK = 0.1, frames = [];                       // [svg, seconds]
  for (let n = 3; n <= NLOOP; n++) { const start = frames.length, cells = []; for (let v = 0; v < n; v++) for (let k = 0; k < n; k++) cells.push([v, k]);
    const nb = bad[n].length, ticks = Math.round((6 - 0.5 - 1.2 - nb * 0.9) / TICK), per = Math.max(1, Math.ceil((n * n - nb) / ticks)), each = Math.max(1, Math.floor(ticks / (n * n - nb)));
    frames.push([frame(n, 0, null), 0.5]);
    for (let c = 0; c < cells.length;) { const [v, k] = cells[c];
      if (isBad(n, v, k)) { frames.push([frame(n, c + 1, [v, k]), 0.9]); c++; continue; }
      let step = 1; while (step < per && c + step < cells.length && !isBad(n, ...cells[c + step])) step++;
      c += step; frames.push([frame(n, c, cells[c - 1]), TICK * (per > 1 ? 1 : each)]); }
    const used = frames.slice(start).reduce((a, f) => a + f[1], 0); if (used > 6 - 0.3) throw new Error("size " + n + " runs " + used + " s");
    frames.push([frame(n, n * n, null), 6 - used]); }
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), "pathgrid-")), b = await chromium.launch(), pg = await b.newPage({ viewport: { width: W, height: H } });
  const css = `html,body{margin:0;background:#fff}svg{display:block}text{font-family:"Liberation Serif","Times New Roman",serif;fill:#111}`;
  await pg.setContent(`<!doctype html><style>${css}</style><svg id="s" width="${W}" height="${H}"></svg>`);
  let list = "";
  for (let i = 0; i < frames.length; i++) { const f = path.join(tmp, String(i).padStart(4, "0") + ".png");
    await pg.evaluate(h => { document.getElementById("s").innerHTML = h; }, frames[i][0]); await pg.screenshot({ path: f });
    list += "file '" + f + "'\nduration " + frames[i][1].toFixed(2) + "\n"; }
  fs.writeFileSync(path.join(tmp, "list.txt"), list);
  const out = "figures/path_grid.gif", total = Math.round(frames.reduce((a, f) => a + f[1], 0) * 100);
  execFileSync("ffmpeg", ["-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", path.join(tmp, "list.txt"), "-fps_mode", "vfr",
    "-vf", "scale=1000:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=24[p];[b][p]paletteuse=dither=none",
    "-final_delay", String(Math.round(frames[frames.length - 1][1] * 100)), "-loop", "0", out]);
  { const g = fs.readFileSync(out), at = []; let sum = 0;                    // make the delays add up exactly
    const skip = i => { while (g[i]) i += g[i] + 1; return i + 1; };
    let i = 13 + (g[10] & 0x80 ? 3 << ((g[10] & 7) + 1) : 0);
    while (g[i] !== 0x3b) { if (g[i] === 0x21) { if (g[i + 1] === 0xf9) { at.push(i + 4); sum += g.readUInt16LE(i + 4); } i = skip(i + 2); }
      else { const f = g[i + 9]; i = skip(i + 10 + (f & 0x80 ? 3 << ((f & 7) + 1) : 0) + 1); } }
    const lastAt = at[at.length - 1]; g.writeUInt16LE(g.readUInt16LE(lastAt) + total - sum, lastAt); fs.writeFileSync(out, g); }
  console.log(frames.length, "frames,", total / 100, "s,", Math.round(fs.statSync(out).size / 1024) + " KB", tmp);
  // the still: finished tables for 3 to 12 nodes
  let h = "", x = 60; const s = 13, base = 250;
  for (let n = 3; n <= NMAX; n++) { h += table(x, base - n * s, s, n, () => true) + `<text x="${x + n * s / 2}" y="${base + 24}" text-anchor="middle" font-size="17">${n} nodes</text>`; x += n * s + 26; }
  h += `<text x="${(x + 34) / 2}" y="${base + 62}" text-anchor="middle" font-size="18">${SENT}</text>`;
  h += `<text x="${(x + 34) / 2}" y="${base + 88}" text-anchor="middle" font-size="15">each row is a node of the path, first to last; each column is a number, 0 to n − 1</text>`;
  const p2 = await b.newPage({ viewport: { width: x + 34, height: base + 110 }, deviceScaleFactor: 2 });
  await p2.setContent(`<!doctype html><style>${css}</style><svg width="${x + 34}" height="${base + 110}">${h}</svg>`);
  await p2.screenshot({ path: "figures/path_grid.png" }); await b.close();
})();
