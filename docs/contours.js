/* The same 46 ellipses and Bézier curve as the original cover.
   Each new case bends the paths once. Nothing animates while reading. */
const illustration = (() => {
  const svg = document.getElementById('contours');
  const ns = 'http://www.w3.org/2000/svg';
  function shape(name, attrs) {
    const el = document.createElementNS(ns, name);
    for (const [key, value] of Object.entries(attrs)) el.setAttribute(key, value);
    svg.appendChild(el);
    return el;
  }
  const rings = Array.from({length: 46}, (_, i) => shape('ellipse', {
    stroke: i < 23 ? '#d6d4c9' : '#f5f1df',
    'stroke-width': 1.1 + .6 * i / 45,
    opacity: .38 + .6 * i / 45
  }));
  const cut = shape('path', {stroke: '#161614', 'stroke-width': 24});
  const line = shape('path', {stroke: '#ff592e', 'stroke-width': 11});
  const start = shape('circle', {r: 13, fill: '#ff592e'});
  const end = shape('path', {fill: '#ff592e'});
  // Two foci, major and minor axes, tilt and a bend in the center line.
  const poses = [
    [242,341,431,194,216,148,157,188,-52,-7, 0, 0, 111,492,11,237,344,482,649,75],
    [216,252,497,292,184,196,171,197,-64,51, 0,-91, 61,347,312,-60,259,661,648,211],
    [241,210,451,345,198,157,210,151,26,111, -58,51, 76,423,425,470,215,6,639,107],
    [218,262,489,272,126,158,165,173,-48,72, -17,30, 62,303,212,31,374,438,653,255]
  ];
  const reduced = window.matchMedia('(prefers-reduced-motion: reduce)');
  let current, destination, animation;
  const fixed = x => Math.round(100 * x) / 100;
  function draw(p) {
    current = p;
    rings.forEach((ring,i) => {
      const t = i / 45, b = Math.sin(t * Math.PI);
      const x = p[0] + (p[2]-p[0])*t + b*p[10];
      const y = p[1] + (p[3]-p[1])*t + b*p[11];
      ring.setAttribute('rx', fixed(p[4] + (p[6]-p[4])*t));
      ring.setAttribute('ry', fixed(p[5] + (p[7]-p[5])*t));
      ring.setAttribute('transform', 'translate('+fixed(x)+' '+fixed(y)+') rotate('+fixed(p[8]+(p[9]-p[8])*t)+')');
    });
    const [x,y,a,b,c,d,u,v] = p.slice(12);
    const trace = 'M'+x+' '+y+' C'+[a,b,c,d,u,v].join(' ');
    cut.setAttribute('d',trace);
    line.setAttribute('d',trace);
    start.setAttribute('cx',x);
    start.setAttribute('cy',y);
    const rad = Math.atan2(v-d,u-c);
    end.setAttribute('d','M19 0L-54 -36L-20 0L-54 36Z');
    end.setAttribute('transform','translate('+u+' '+v+') rotate('+(rad*180/Math.PI)+')');
  }
  return (index, revealed) => {
    const next = poses[index].slice();
    if (revealed && index < 3) {
      next[8] += 14;
      next[9] -= 22;
      next[11] += 31;
      next[15] += 46;
      next[17] -= 109;
    }
    if (destination && next.every((v,i)=>v === destination[i])) return;
    destination = next;
    cancelAnimationFrame(animation);
    if (!current || reduced.matches) return draw(next);
    const from = current, startTime = performance.now();
    function frame(time) {
      const t = Math.min(1, Math.max(0,(time-startTime)/610));
      const k = (1-Math.cos(Math.PI*t)) / 2;
      draw(from.map((v,i)=>fixed(v + (next[i]-v)*k)));
      if (t < 1) animation = requestAnimationFrame(frame);
    }
    animation = requestAnimationFrame(frame);
  };
})();
