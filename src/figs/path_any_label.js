// A loop for one classical statement (Flandrin, Fournier and Germa 1983, as quoted in the survey literature):
// on a path, any node can be given any number in a graceful labelling, except in five cases:
// 3 nodes, the middle node, number 1; 5 nodes, the middle node, number 2; 7 nodes, the 2nd, 4th or 6th node, number 3.
// (Numbers run from 0 to n-1.) The exceptions were confirmed here by trying every labelling of every path of 3 to 10
// nodes; the search is in check() below and runs before anything is drawn.
// Part 1 (12 s): the path of six nodes; its third node is given 0, 1, 2, 3, 4, 5 in turn, each time in a graceful labelling.
//                Left: the linear diagram. Right: the same path drawn as a chain.
// Part 2 (6 s):  the five exceptions.
//   figures/path_any_label.gif   18 s
// Run: node src/figs/path_any_label.js      (needs playwright with chromium, and ffmpeg)
const { chromium } = require("playwright");
const { execFileSync } = require("child_process");
const fs = require("fs"), os = require("os"), path = require("path");

function check() {                                    // every labelling of the path of n nodes, n = 3..10
  const bad = {}, found = {};
  for (let n = 3; n <= 10; n++) { const ok = new Set(), p = [], used = Array(n).fill(false), lens = Array(n).fill(false);
    (function rec(i) { if (i === n) { p.forEach((k, v) => { const key = v + "," + k; if (!ok.has(key)) { ok.add(key); if (n === 6) found[key] = p.slice(); } }); return; }
      for (let k = 0; k < n; k++) { if (used[k]) continue; const d = i ? Math.abs(k - p[i - 1]) : 0; if (i && lens[d]) continue;
        used[k] = true; if (i) lens[d] = true; p[i] = k; rec(i + 1); used[k] = false; if (i) lens[d] = false; } p.length = i; })(0);
    bad[n] = []; for (let v = 0; v < n; v++) for (let k = 0; k < n; k++) if (!ok.has(v + "," + k)) bad[n].push([v + 1, k]); }
  return { bad, found };
}
const { bad, found } = check();
console.log("impossible (node counted from 1, number):", JSON.stringify(bad));
const want = { 3: [[2, 1]], 4: [], 5: [[3, 2]], 6: [], 7: [[2, 3], [4, 3], [6, 3]], 8: [], 9: [], 10: [] };
if (JSON.stringify(bad) !== JSON.stringify(want)) throw new Error("the exceptions are not the five in the statement");

const W = 1200, H = 385, FPS = 20, N = 6, V = 2, U = 60, LY = 290, XL = 300 - 2.5 * U, XR = 700, DR = 80, YR = 215, CY = 350;
const LABELLINGS = [0, 1, 2, 3, 4, 5].map(k => found[V + "," + k]);          // LABELLINGS[k][i] = number on the i-th node of the path
const YEL = "#ffe98a", RED = "#d0021b";
const node = (x, y, t, o = {}) => `<circle cx="${x}" cy="${y}" r="15" fill="#fff" stroke="${o.red ? RED : "#111"}" stroke-width="2.2"/>` +
  (t === "" ? "" : `<text x="${x}" y="${y + 6}" text-anchor="middle" font-size="18" opacity="${o.op ?? 1}" style="fill:${o.red ? RED : "#111"}">${t}</text>`);
const elab = (x, y, t, op) => `<g opacity="${op}"><circle cx="${x}" cy="${y}" r="10.5" fill="#fff"/><text x="${x}" y="${y + 6}" text-anchor="middle" font-size="18" font-style="italic">${t}</text></g>`;

function part1(k, w, k2) {                            // labelling k at opacity 1-w, labelling k2 at opacity w
  let h = `<line x1="25" x2="575" y1="${LY}" y2="${LY}" stroke="#ccc" stroke-width="1.5"/>`;
  const ringL = XL + (k + (k2 - k) * w) * U;          // the chosen node's place on the line moves with its number
  h += `<circle cx="${ringL}" cy="${LY}" r="22" fill="${YEL}"/><circle cx="${XR + V * DR}" cy="${YR}" r="22" fill="${YEL}"/>`;
  for (const [kk, op] of [[k, 1 - w], [k2, w]]) { if (op <= 0) continue; const p = LABELLINGS[kk];
    for (let i = 0; i < N - 1; i++) { const a = Math.min(p[i], p[i + 1]), b = Math.max(p[i], p[i + 1]), xa = XL + a * U, xb = XL + b * U, hh = 4 / 3 * (b - a) * U / 2;
      h += `<path d="M${xa} ${LY} C${xa} ${LY - hh} ${xb} ${LY - hh} ${xb} ${LY}" fill="none" stroke="#111" stroke-width="2.5" opacity="${op}"/>`;
      h += elab((xa + xb) / 2, LY - 0.75 * hh, b - a, op); } }
  for (let i = 0; i < N - 1; i++) h += `<line x1="${XR + i * DR}" y1="${YR}" x2="${XR + (i + 1) * DR}" y2="${YR}" stroke="#111" stroke-width="2.5"/>`;
  for (const [kk, op] of [[k, 1 - w], [k2, w]]) { if (op <= 0) continue; const p = LABELLINGS[kk];
    for (let i = 0; i < N - 1; i++) h += elab(XR + (i + 0.5) * DR, YR, Math.abs(p[i] - p[i + 1]), op); }
  for (let s = 0; s < N; s++) h += node(XL + s * U, LY, s);
  for (let i = 0; i < N; i++) { h += node(XR + i * DR, YR, "");
    for (const [kk, op] of [[k, 1 - w], [k2, w]]) if (op > 0) h += `<text x="${XR + i * DR}" y="${YR + 6}" text-anchor="middle" font-size="18" opacity="${op}">${LABELLINGS[kk][i]}</text>`; }
  h += `<text x="300" y="${CY}" text-anchor="middle" font-size="18">On a path, any node can be given any number in a graceful labelling</text>`;
  return h;
}
function part2() {
  let h = ""; const rows = [[3, 95], [5, 175], [7, 255]], D = 70;
  for (const [n, y] of rows) { const x0 = 600 - (n - 1) / 2 * D;
    h += `<text x="${600 - 3 * D - 60}" y="${y + 6}" text-anchor="end" font-size="18">${n} nodes</text>`;
    for (let i = 0; i < n - 1; i++) h += `<line x1="${x0 + i * D}" y1="${y}" x2="${x0 + (i + 1) * D}" y2="${y}" stroke="#111" stroke-width="2.5"/>`;
    for (let i = 0; i < n; i++) { const b = bad[n].find(q => q[0] === i + 1); h += b ? node(x0 + i * D, y, b[1], { red: true }) : node(x0 + i * D, y, ""); } }
  h += `<text x="600" y="${CY}" text-anchor="middle" font-size="18">except in five cases: a node marked in red cannot be given the number shown</text>`;
  return h;
}

(async () => {
  const frames = [];                                  // [svg, seconds]
  const fade = (a, b, sec) => { const n = Math.round(sec * FPS); for (let f = 1; f < n; f++) { const w = f / n, e = w * w * (3 - 2 * w); frames.push([b ? a(e) : a(e), 1 / FPS]); } };
  for (let k = 0; k < N; k++) { frames.push([part1(k, 0, k), 1.6]);
    if (k < N - 1) fade(w => part1(k, w, k + 1), 1, 0.4);
    else fade(w => `<g opacity="${1 - w}">${part1(k, 0, k)}</g><g opacity="${w}">${part2()}</g>`, 1, 0.4); }
  frames.push([part2(), 5.6]); fade(w => `<g opacity="${1 - w}">${part2()}</g><g opacity="${w}">${part1(0, 0, 0)}</g>`, 1, 0.4);
  // each fade has one frame fewer than its length; give the missing twentieth to the hold before it
  let total = frames.reduce((a, f) => a + f[1], 0); frames[frames.length - 1][1] += 18 - total;
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), "pathany-")), b = await chromium.launch(), pg = await b.newPage({ viewport: { width: W, height: H } });
  await pg.setContent(`<!doctype html><style>html,body{margin:0;background:#fff}svg{display:block}text{font-family:"Liberation Serif","Times New Roman",serif;fill:#111}</style><svg id="s" width="${W}" height="${H}"></svg>`);
  let list = "";
  for (let i = 0; i < frames.length; i++) { const f = path.join(tmp, String(i).padStart(4, "0") + ".png");
    await pg.evaluate(h => { document.getElementById("s").innerHTML = h; }, frames[i][0]); await pg.screenshot({ path: f });
    list += "file '" + f + "'\nduration " + frames[i][1].toFixed(2) + "\n"; }
  await b.close(); fs.writeFileSync(path.join(tmp, "list.txt"), list);
  const out = "figures/path_any_label.gif";
  execFileSync("ffmpeg", ["-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", path.join(tmp, "list.txt"), "-fps_mode", "vfr",
    "-vf", "scale=1000:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=32[p];[b][p]paletteuse=dither=none",
    "-final_delay", String(Math.round(frames[frames.length - 1][1] * 100)), "-loop", "0", out]);
  { const g = fs.readFileSync(out), at = []; let sum = 0;                    // make the delays add up to exactly 18 s
    const skip = i => { while (g[i]) i += g[i] + 1; return i + 1; };
    let i = 13 + (g[10] & 0x80 ? 3 << ((g[10] & 7) + 1) : 0);
    while (g[i] !== 0x3b) { if (g[i] === 0x21) { if (g[i + 1] === 0xf9) { at.push(i + 4); sum += g.readUInt16LE(i + 4); } i = skip(i + 2); }
      else { const f = g[i + 9]; i = skip(i + 10 + (f & 0x80 ? 3 << ((f & 7) + 1) : 0) + 1); } }
    const lastAt = at[at.length - 1]; g.writeUInt16LE(g.readUInt16LE(lastAt) + 1800 - sum, lastAt); fs.writeFileSync(out, g); console.log(at.length, "frames,", sum / 100, "s before the fix"); }
  console.log(tmp, Math.round(fs.statSync(out).size / 1024) + " KB");
})();
