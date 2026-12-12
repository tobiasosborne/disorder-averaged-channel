#!/usr/bin/env python3
"""Assemble page/index.html: the template, the simulator and drawing code, subset fonts, and the disorder
average of the four launches (mag.Chan: mean over antithetic pairs, current zero where not resolved) (every third time, cropped, eight bits a value, gzip, base64).

    uv run --with numpy --with scipy --with fonttools --with brotli python page/build.py
"""
import base64, gzip, io, json, os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import mag

HERE = os.path.dirname(os.path.abspath(__file__))
# page name, run, crop (xa, xb, ya, yb) in sites, every n-th frame, floor of the wind map (as in app.js)
RUNS = [('hall', 'hall', (-62, 46, -15, 15), 3, 1e-7), ('hallm', 'hallm', (-46, 62, -15, 15), 3, 1e-7),
        ('orbit', 'orbit2', (-9, 19, -14, 14), 3, 1e-6), ('coast', 'ring', (-40, 40, -40, 40), 3, 1e-6)]


def pack():
    meta = []; chunks = []; off = 0
    for name, run, (xa, xb, ya, yb), every, floor in RUNS:
        r = mag.Chan(run); R = r.R; res, relp = r.report(floor); ks = list(range(0, len(r.t), every))
        sl = (slice(xa + R, xb + R + 1), slice(ya + R, yb + R + 1)); nx = xb - xa + 1; ny = yb - ya + 1
        out = np.zeros((len(ks), 3, ny, nx), np.uint8)
        for n, k in enumerate(ks):
            rho, sx, sy = r.fields(k); rho, sx, sy = rho[sl].T, sx[sl].T, sy[sl].T        # [iy, ix]
            out[n, 0] = np.clip(np.round((np.log10(np.maximum(rho, 1e-30)) + 8) * 28), 0, 255)
            m = np.hypot(sx, sy)
            out[n, 1] = np.clip(np.round((np.log10(np.maximum(m, 1e-30)) + 10) * 25), 0, 255)
            out[n, 2] = np.round(np.arctan2(sy, sx) / (2 * np.pi) * 256).astype(int) % 256
        b = out.tobytes(); chunks.append(b)
        a = r.meta['alpha']
        meta.append(dict(name=name, nx=nx, ny=ny, x0=xa, y0=ya, frames=len(ks), offset=off, times=[round(float(r.t[k]), 2) for k in ks],
                         samples=r.samples, res=int(np.floor(100 * res)), relp=(round(100 * relp, 1) if relp >= 0.01 else round(100 * relp, 2)), sigma=r.meta['sigma'], force=r.meta['force'], L=r.L,
                         flux=('−' if a < 0 else '') + '1/%d' % round(1 / abs(a))))
        off += len(b)
    raw = b''.join(chunks); z = gzip.compress(raw, 9)
    print('recorded fields: %.2f MB raw, %.2f MB gzip' % (len(raw) / 1e6, len(z) / 1e6))
    for m in meta: print('  %-6s %6d potentials; probability to %s per cent; %d per cent of the currents above the floor resolved' % (m['name'], m['samples'], m['relp'], m['res']))
    return json.dumps(meta), base64.b64encode(z).decode(), ', '.join(format(n, ',') for n in sorted({m['samples'] for m in meta}))


def fonts():
    from fontTools import subset
    from fontTools.ttLib import TTFont
    faces = [('Old Standard TT', 'normal', 400, '../fonts/OldStandard-Regular.ttf'), ('Old Standard TT', 'italic', 400, '../fonts/OldStandard-Italic.ttf'),
             ('Old Standard TT', 'normal', 700, '../fonts/OldStandard-Bold.ttf'), ('Abril Fatface', 'normal', 400, '../fonts/AbrilFatface-Regular.ttf'),
             ('Cutive Mono', 'normal', 400, '../../fonts/CutiveMono-Regular.ttf')]
    uni = list(range(0x20, 0x7F)) + list(range(0xA0, 0x100)) + [0x2212, 0x2013, 0x2014, 0x2019, 0x201C, 0x201D, 0x2070, 0xB9, 0xB2, 0xB3, 0x2074, 0x2075, 0x2076, 0x207B, 0x2002]
    css = []
    for fam, style, weight, path in faces:
        f = TTFont(os.path.join(HERE, path)); opt = subset.Options(); opt.flavor = 'woff2'; opt.layout_features = ['kern', 'liga']
        s = subset.Subsetter(opt); s.populate(unicodes=uni); s.subset(f); f.flavor = 'woff2'
        buf = io.BytesIO(); f.save(buf)
        css.append("@font-face { font-family: '%s'; font-style: %s; font-weight: %d; font-display: swap; src: url(data:font/woff2;base64,%s) format('woff2'); }"
                   % (fam, style, weight, base64.b64encode(buf.getvalue()).decode()))
        print('font %-16s %-6s %d: %.0f kB' % (fam, style, weight, len(buf.getvalue()) / 1e3))
    return '\n'.join(css)


if __name__ == '__main__':
    t = open(os.path.join(HERE, 'template.html')).read()
    meta, blob, npot = pack()
    sim = open(os.path.join(HERE, 'sim.js')).read().replace("if (typeof module !== 'undefined') module.exports = { Sim, besselJ, mulberry32 };", '')
    for key, val in (('/*FONTS*/', fonts()), ('/*NPOT*/', npot), ('/*META*/', meta), ('/*BLOB*/', blob), ('/*SIM*/', sim), ('/*APP*/', open(os.path.join(HERE, 'app.js')).read())):
        assert key in t; t = t.replace(key, val)
    open(os.path.join(HERE, 'index.html'), 'w').write(t)
    print('index.html: %.2f MB' % (len(t.encode()) / 1e6))
