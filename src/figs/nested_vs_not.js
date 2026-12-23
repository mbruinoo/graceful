// Two four-node linear diagrams, one arc of each length 1, 2, 3, no two arcs crossing.
// Left: each arc lies under the next longer one (nested): a tree. Right: arcs 1 and 2 sit side by side: a loop, node 1 left out.
//   figures/nested_vs_not.png
// Run: node src/figs/nested_vs_not.js   (needs playwright with chromium)
const { chromium } = require("playwright");
const RED = "#d0021b", U = 80, LY = 200;
function diagram(x0, arcs, red, cap) {
  let h = `<line x1="${x0 - 40}" x2="${x0 + 3 * U + 40}" y1="${LY}" y2="${LY}" stroke="#ccc" stroke-width="1.5"/>`;
  arcs.forEach(([a, b], i) => { const xa = x0 + a * U, xb = x0 + b * U, hh = 4 / 3 * (b - a) * U / 2, col = red[i] ? RED : "#111";
    h += `<path d="M${xa} ${LY} C${xa} ${LY - hh} ${xb} ${LY - hh} ${xb} ${LY}" fill="none" stroke="${col}" stroke-width="2.5"/>`;
    h += `<circle cx="${(xa + xb) / 2}" cy="${LY - 0.75 * hh}" r="11" fill="#fff"/><text x="${(xa + xb) / 2}" y="${LY - 0.75 * hh + 6}" text-anchor="middle" font-size="18" font-style="italic" style="fill:${col}">${b - a}</text>`; });
  for (let k = 0; k < 4; k++) h += `<circle cx="${x0 + k * U}" cy="${LY}" r="15" fill="#fff" stroke="#111" stroke-width="2.2"/><text x="${x0 + k * U}" y="${LY + 6}" text-anchor="middle" font-size="18">${k}</text>`;
  cap.forEach((t, j) => { h += `<text x="${x0 + 1.5 * U}" y="${LY + 55 + j * 23}" text-anchor="middle" font-size="18">${t}</text>`; });
  return h;
}
(async () => {
  const b = await chromium.launch(), pg = await b.newPage({ viewport: { width: 800, height: 310 }, deviceScaleFactor: 2 });
  await pg.setContent(`<!doctype html><style>body{margin:0;background:#fff}text{font-family:"Liberation Serif",serif;fill:#111}</style>
    <svg width="800" height="310">${diagram(90, [[0, 3], [0, 2], [1, 2]], [0, 0, 0], ["Each edge sits under the next longer one:", "a tree."])}
    ${diagram(470, [[0, 3], [0, 2], [2, 3]], [1, 1, 1], ["No edges cross, but 1 and 2 sit side by side:", "a loop, and node 1 is left out."])}</svg>`);
  await pg.screenshot({ path: "figures/nested_vs_not.png" }); await b.close();
})();
