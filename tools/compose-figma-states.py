import re, os, sys, json, subprocess

PARTS = 'parts'
os.makedirs(PARTS, exist_ok=True)

def fetch(prefix, h):
    p = os.path.join(PARTS, h + '.svg')
    if not os.path.exists(p):
        url = f'https://www.figma.com/api/mcp/asset/{prefix}/{h}.svg'
        subprocess.run(['curl', '-sf', '-L', '-o', p, url], check=True)
    return p

def intrinsic(txt):
    w = re.search(r'\bwidth="([\d.]+)"', txt); h = re.search(r'\bheight="([\d.]+)"', txt)
    vb = re.search(r'viewBox="([-\d.\s]+)"', txt)
    if vb:
        a = [float(v) for v in vb.group(1).split()]
        return a[2], a[3], a[0], a[1]
    return float(w.group(1)), float(h.group(1)), 0.0, 0.0

def inner(txt):
    m = re.search(r'<svg[^>]*>(.*)</svg>', txt, re.S)
    return m.group(1)

def namespace(body, n):
    ids = set(re.findall(r'\bid="([^"]+)"', body))
    for i in sorted(ids, key=len, reverse=True):
        body = body.replace(f'id="{i}"', f'id="p{n}_{i}"')
        body = body.replace(f'url(#{i})', f'url(#p{n}_{i})')
        body = body.replace(f'xlink:href="#{i}"', f'xlink:href="#p{n}_{i}"')
        body = body.replace(f'href="#{i}"', f'href="#p{n}_{i}"')
    return body

def build(state, out):
    ox, oy = state['artwork']
    parts = []
    for n, L in enumerate(state['layers']):
        txt = open(fetch(state['prefix'], L['h'])).read()
        vw, vh, vx, vy = intrinsic(txt)
        l, t, w, hh = L['box']
        it, ir, ib, il = L['inset']
        x = ox + l + w * il / 100.0
        y = oy + t + hh * it / 100.0
        bw = w * (1 - il / 100.0 - ir / 100.0)
        bh = hh * (1 - it / 100.0 - ib / 100.0)
        sx, sy = bw / vw, bh / vh
        if L.get('flip'):
            tr = f'translate({x + bw:.3f},{y:.3f}) scale({-sx:.5f},{sy:.5f}) translate({-vx:.3f},{-vy:.3f})'
        else:
            tr = f'translate({x:.3f},{y:.3f}) scale({sx:.5f},{sy:.5f}) translate({-vx:.3f},{-vy:.3f})'
        style = ' style="mix-blend-mode:overlay"' if L.get('blend') else ''
        parts.append(f'<g transform="{tr}"{style}>{namespace(inner(txt), n)}</g>')
    if state.get('mirror'):
        parts = [f'<g transform="translate(348,0) scale(-1,1)">' + ''.join(parts) + '</g>']
    vb = state.get('viewBox', '-16 -16 380 158')
    filt = ''
    if state.get('glow'):
        filt = ' filter="url(#stateglow)"'
    defs = ('<defs><filter id="stateglow" x="-30%" y="-40%" width="160%" height="190%">'
            f'<feDropShadow dx="0" dy="0" stdDeviation="6.5" flood-color="{state.get("glow")}" flood-opacity="0.45"/>'
            '</filter></defs>') if state.get('glow') else ''
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
           f'viewBox="{vb}" fill="none">{defs}<g style="isolation:isolate"{filt}>' + ''.join(parts) + '</g></svg>')
    open(out, 'w').write(svg)
    print('wrote', out, len(svg))

if __name__ == '__main__':
    spec = json.load(open(sys.argv[1]))
    for name, st in spec.items():
        build(st, name + '.svg')
