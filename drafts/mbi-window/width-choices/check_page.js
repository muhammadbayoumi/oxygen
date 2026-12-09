const fs = require("fs");
const html = fs.readFileSync(process.argv[2], "utf8");
const script = html.slice(html.lastIndexOf("<script>") + 8, html.lastIndexOf("</script>"));
const figTags = [...html.matchAll(/<div class="fig" ([^>]*)>/g)].map(m => {
  const ds = {}; for (const a of m[1].matchAll(/data-([a-z]+)="([^"]*)"/g)) ds[a[1]] = a[2]; return ds; });
const figs = figTags.map(ds => {
  const svg = { attrs: {}, innerHTML: "", setAttribute(k, v) { this.attrs[k] = v; } };
  return { dataset: ds, style: {}, clientWidth: Number(process.argv[3] || 400), querySelector: () => svg, svg };
});
global.document = { querySelectorAll: () => figs };
global.ResizeObserver = class { constructor(cb) { this.cb = cb; } observe() {} };
eval(script);
for (const f of figs) {
  const s = f.svg.innerHTML;
  const rects = (s.match(/<rect/g) || []).length, texts = (s.match(/<text/g) || []).length;
  const nums = [...s.matchAll(/class="num"[^>]*>([^<]+)</g)].map(m => m[1]).join(" ");
  const caps = [...s.matchAll(/class="cap"[^>]*>([^<]+)</g)].map(m => m[1]).join(" | ");
  console.log(JSON.stringify(f.dataset), "h=" + f.style.height, "rects=" + rects, "texts=" + texts, "NaN=" + /NaN|undefined/.test(s));
  console.log("   caps:", caps); console.log("   nums:", nums);
}
