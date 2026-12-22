"""Draws everything except the contribution panel: python scripts/build.py"""
from kit import *
PHOTOS = json.loads((ROOT / "scripts/photos.json").read_text())

RECORD = [("name", ['"M. Mustafa Kapıcı"']), ("role", ['"AI engineer"']), ("company", ['"AILAYZER"']), ("vision", ["[", '"PyTorch"', ", ", '"OpenCV"', "]"]),
          ("llm", ["[", '"LangGraph"', ", ", '"Gemini"', "]"]), ("library", ['"mkyz"']), ("research", ['"TÜBİTAK Space"'])]
def banner(m):
    """The site's hero story: loose characters settle into a record, then come apart again."""
    rnd = random.Random(21); W, H = (400, 640) if m else (840, 470)
    nx, ny, ns = (24, 92, 43) if m else (40, 118, 76)
    name = "M. Mustafa Kapıcı"; o = []
    px, py, pw, ph = (24, 246, 352, 340) if m else (412, 178, 388, 252)
    if m: ph = 342
    fs = 14.5 if m else 15; lh = 34 if m else 25.5; adv = .6 * fs
    o.append(f'<rect class="doc" x="{px+.5}" y="{py+.5}" width="{pw}" height="{ph}" fill="{ELEV}" stroke="{LINE2}"/>')
    cells = []
    def put(s, col, row, c):
        cells.extend((ch, px + 20 + (col + i) * adv, py + (36 if m else 32) + row * lh, c) for i, ch in enumerate(s) if ch != " ")
    put("{", 0, 0, DIM)
    for r, (k, vals) in enumerate(RECORD, 1):
        put(f'"{k}":', 2, r, DIM); col = len(k) + 6
        for v in vals: put(v, col, r, TEXT if v.strip("[], ") else DIM); col += len(v)
        if r < len(RECORD): put(",", col, r, DIM)
    put("}", 0, len(RECORD) + 1, DIM)
    # deliberately loose: spread over the free part of the canvas, each at its own depth
    for ch, x, y, c in cells:
        depth = rnd.random(); sx = rnd.uniform(10, W - 10) if m else rnd.uniform(250, W + 20)
        sy = rnd.uniform(150, H) if m else rnd.uniform(0, H)
        while not m and sx < 370 and 160 < sy < 290: sx, sy = rnd.uniform(250, W), rnd.uniform(0, H)
        while m and 40 < sy < 190: sy = rnd.uniform(0, H)
        k = fs / 1000
        o.append(f'<g class="c" style="--x:{sx-x:.0f}px;--y:{sy-y:.0f}px;--r:{rnd.uniform(-80,80):.0f}deg;--s:{.7+depth*1.1:.2f};--o:{.12+depth*.45:.2f};animation-delay:{rnd.uniform(0,.9):.2f}s"><path transform="translate({x:.1f} {y:.1f}) scale({k:.4f})" fill="{c}" d="{G["mono"][ch][1]}"/></g>')
    o.append(text(name, nx, ny, ns, TEXT, "light", -.04))
    dx = nx + width(name, ns, "light", -.04)
    o.append(f'<circle cx="{dx+ns*.1:.1f}" cy="{ny-ns*.055:.1f}" r="{ns*.066:.1f}" fill="{MINT}"/>')
    sub = ["AI engineer. I turn documents,", "images and data into systems", "that run in production."]
    for i, l in enumerate(sub): o.append(text(l, nx + (0 if m else 3), (138 if m else 204) + i * (27 if m else 30), 18 if m else 20, DIM))
    T = 15
    css = (f".c{{transform-box:fill-box;transform-origin:center;animation:a {T}s cubic-bezier(.65,0,.35,1) infinite both}}"
           "@keyframes a{0%,5%{transform:translate(var(--x),var(--y)) rotate(var(--r)) scale(var(--s));opacity:var(--o)}24%,86%{transform:none;opacity:1}100%{transform:translate(var(--x),var(--y)) rotate(var(--r)) scale(var(--s));opacity:var(--o)}}"
           f".doc{{animation:d {T}s ease infinite both}}@keyframes d{{0%,14%{{opacity:0}}24%,88%{{opacity:1}}97%,100%{{opacity:0}}}}")
    return panel(W, H, "".join(o), "M. Mustafa Kapıcı, AI engineer", css)

def company(m):
    W, H = (400, 236) if m else (840, 170); x = 24 if m else 40; s = 25; y = 58
    o = text("AILAYZER", x, y, s, TEXT, "logo", .1); dx = x + width("AILAYZER", s, "logo", .1)
    o += f'<circle cx="{dx+3:.1f}" cy="{y-2.6}" r="2.8" fill="{MINT}"/>'
    if m:
        o += text("We build production ML", x, 104, 25, TEXT, "light", -.03) + text("systems. You own them.", x, 134, 25, TEXT, "light", -.03)
        bx, by = x, 166
    else:
        o += text("We build production ML systems. You own them.", x, 103, 27, TEXT, "light", -.03) + text("Document intelligence, computer vision and ML analytics for SaaS.", x, 135, 16, DIM)
        bx, by = W - 40 - 140, 34
    o += f'<rect x="{bx+.5}" y="{by+.5}" width="140" height="42" rx="4" fill="none" stroke="{MUTE}"/>' + text("visit_site()", bx + 70, by + 26, 14, TEXT, "monob", 0, "middle")
    return panel(W, H, o, "AILAYZER", fill=ELEV)

# ---- small line figures, 200 x 150, white and grey only ----
def dot(x, y, r, c=TEXT, a=1): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}" opacity="{a}"/>'
def fig_mkyz(r):
    L = [[(28, 35 + 27 * i) for i in range(4)], [(76, 22 + 27 * i) for i in range(5)], [(124, 35 + 27 * i) for i in range(4)], [(172, 75)]]
    o = [rule(*p, *q, MUTE) for a, b in zip(L, L[1:]) for p in a for q in b]
    path = [L[0][1], L[1][3], L[2][1], L[3][0]]
    o += [rule(*p, *q, TEXT) for p, q in zip(path, path[1:])]
    return "".join(o) + "".join(f'<circle cx="{x}" cy="{y}" r="4.5" fill="{TEXT if (x, y) in path else BG}" stroke="{TEXT if (x, y) in path else DIM}"/>' for l in L for x, y in l)
def fig_astro(r):
    o = [dot(r.uniform(8, 192), r.uniform(8, 142), r.uniform(.5, 1.5), DIM, .8) for _ in range(70)]
    for x, y, s in ((62, 52, 15), (138, 92, 22), (44, 112, 10)):
        o += [dot(x, y, s * .22), f'<circle cx="{x}" cy="{y}" r="{s*.52:.1f}" fill="none" stroke="{MUTE}"/>', f'<rect x="{x-s}.5" y="{y-s}.5" width="{2*s}" height="{2*s}" fill="none" stroke="{TEXT}"/>']
    return "".join(o) + rule(112, 36, 176, 22, TEXT)
def fig_sat(r):
    """Real EuroSAT tiles from the repository's samples folder, in grey."""
    return "".join(f'<image x="{19+(i%3)*54}" y="{-6+(i//3)*54}" width="53" height="53" href="data:image/jpeg;base64,{b}"/>' for i, b in enumerate(PHOTOS["tiles"][:9])) + f'<rect x="72.5" y="47.5" width="54" height="54" fill="none" stroke="{TEXT}" stroke-width="1.5"/>'
def fig_crypto(r):
    v, p = 98, []
    for i in range(23): v = max(44, min(118, v + r.gauss(-1.2, 8))); p.append((16 + i * 5, round(v, 1)))
    x, y = p[-1]
    return "".join(rule(16, k, 186, k, LINE) for k in (30, 60, 90, 120)) + f'<path d="M{x} {y}L186 {y-34}V{y+18}Z" fill="{LINE2}"/><path d="M{"L".join(f"{a} {b}" for a, b in p)}" fill="none" stroke="{TEXT}" stroke-width="1.5"/><path d="M{x} {y}L186 {y-10}" stroke="{TEXT}" stroke-width="1.5" stroke-dasharray="3 4"/>' + dot(x, y, 3.5)
def fig_rag(r):
    pts = [(r.uniform(16, 184), r.uniform(14, 136)) for _ in range(46)]; q = (104, 74)
    near = sorted(pts, key=lambda p: math.dist(p, q))[:6]
    return f'<circle cx="104" cy="74" r="{math.dist(near[-1], q)+7:.1f}" fill="none" stroke="{MUTE}" stroke-dasharray="3 4"/>' + "".join(rule(*q, round(x, 1), round(y, 1), DIM) for x, y in near) + "".join(dot(x, y, 3 if (x, y) in near else 2, TEXT if (x, y) in near else MUTE) for x, y in pts) + f'<rect x="98.5" y="68.5" width="11" height="11" fill="{TEXT}"/>'

WORK = [("eurosat", "EuroSAT classification", ["Sorts satellite tiles into 10 land types. Compares", "Swin Transformer with ConvNeXt."], ["PyTorch", "timm", "Gradio"], fig_sat),
        ("gemini-rag", "Gemini-LangGraph", ["Answers questions from your own PDFs. Streams", "replies through FastAPI to a React app."], ["LangGraph", "ChromaDB", "FastAPI"], fig_rag),
        ("crypto", "crypto-forecaster", ["Forecasts prices with LSTM, GRU and Transformer.", "Tests them walk-forward."], ["PyTorch", "Streamlit", "DDP"], fig_crypto)]
def work(slug, name, desc, tg, fig, m):
    art = fig(random.Random(9))
    if m:
        words = " ".join(desc).split(); lines = [""]
        for w in words:
            if width(lines[-1] + " " + w, 17) > 350: lines.append("")
            lines[-1] = (lines[-1] + " " + w).strip()
        H = 150 + 46 + len(lines) * 25 + 62
        o = f'<rect width="400" height="150" fill="{ELEV}"/><svg x="100" width="200" height="150">{art}</svg>' + rule(0, 150.5, 400, 150.5) + text(name, 24, 190, 24, TEXT, "sans", -.02)
        o += "".join(text(l, 24, 220 + i * 25, 17, DIM) for i, l in enumerate(lines)) + tags(tg, 24, H - 46)
        return panel(400, H, o, name)
    o = f'<rect width="200" height="164" fill="{ELEV}"/><g transform="translate(0 7)">{art}</g>' + rule(200.5, 0, 200.5, 164) + text(name, 232, 45, 25, TEXT, "sans", -.02)
    o += "".join(text(l, 232, 75 + i * 23, 16, DIM) for i, l in enumerate(desc)) + tags(tg, 232, 118)
    o += f'<path d="M776 82h26m-9-9l9 9l-9 9" fill="none" stroke="{DIM}" stroke-width="1.5"/>'
    return panel(840, 164, o, name)

def caption(m, W, y, name, desc, tg):
    """Title, text and tags under a wide picture. Returns the drawing and its height."""
    x = 24 if m else 32; o = rule(0, y + .5, W, y + .5) + text(name, x, y + 44, 24 if m else 26, TEXT, "sans", -.02)
    o += "".join(text(l, x, y + 74 + i * 24, 16.5 if m else 16, DIM) for i, l in enumerate(desc))
    if m: ty = y + 74 + len(desc) * 24; return o + tags(tg, x, ty, 384), ty + 54 - y
    wd = sum(width(t, 13, "mono") + 30 for t in tg) - 8
    return o + tags(tg, W - 32 - wd, y + 24), 122

# scores printed by the model next to these boxes, keyed by box centre in the 800 x 600 frame
SCORES = [(132, 71, "0.975"), (172, 148, "0.983"), (328, 244, "0.984"), (640, 312, "0.969"), (558, 331, "0.956"), (253, 289, "0.952")]
def astro(m):
    """A real telescope frame with the boxes the model drew on it (pred_output/output_image_part_1)."""
    W, PH, x0, y0, k, src = (400, 320, 60, 40, 400/380, "tall") if m else (840, 420, 0, 40, 1.05, "wide"); T = 12
    o = [f'<image width="{W}" height="{PH}" preserveAspectRatio="none" href="data:image/jpeg;base64,{PHOTOS[src]}"/>']
    for x, y, w, h in PHOTOS["boxes"]:
        X, Y, w, h = (x - x0) * k, (y - y0) * k, w * k, h * k
        if X < 4 or Y < 4 or X + w > W - 4 or Y + h > PH - 4: continue
        cx, cy = x + w / k / 2, y + h / k / 2; sc = next((s for a, b, s in SCORES if abs(a - cx) < 7 and abs(b - cy) < 7), None)
        g = f'<rect x="{X-2:.1f}" y="{Y-2:.1f}" width="{w+4:.1f}" height="{h+4:.1f}" fill="none" stroke="{TEXT}" stroke-width="1.2"/>'
        if sc and X + w + 52 < W: g += f'<rect x="{X+w+5:.1f}" y="{Y-1:.1f}" width="46" height="19" fill="{BG}"/>' + text(sc, X + w + 9, Y + 13, 13.5, TEXT, "mono")
        o.append(f'<g class="b" style="animation-delay:{(X + w) / W * 4:.2f}s">{g}</g>')
    o.append(f'<rect class="scan" x="-1" width="1" height="{PH}" fill="{MINT}" opacity="0"/>')
    desc = ["Finds stars and streaks in telescope images.", "Boxes and scores are real model output."]
    cap, ch = caption(m, W, PH, "astro-psf-detection", desc, ["PyTorch", "ResNet-50", "SDSS"])
    css = (f".b{{animation:b {T}s linear infinite both}}@keyframes b{{0%,4%{{opacity:0}}5.5%,60%{{opacity:1}}64%,100%{{opacity:0}}}}"
           f".scan{{animation:s {T}s linear infinite}}@keyframes s{{0%,4%{{opacity:0;transform:none}}4.1%{{opacity:1;transform:none}}37.4%{{opacity:1;transform:translateX({W}px)}}37.5%,100%{{opacity:0;transform:translateX({W}px)}}}}")
    return panel(W, PH + ch, "".join(o) + f'<rect y="{PH}" width="{W}" height="{ch}" fill="{BG}"/>' + cap, "astro-psf-detection", css)

# Recorded from a real run on scikit-learn's breast cancer dataset. ">" is typed, the rest sums up its output.
RUN = {False: [">data = mkyz.prepare_data(\"tumors.csv\", target_column=\"target\")", "569 rows read. 171 outliers removed. 318 train, 80 test.",
               ">model = mkyz.train(data, task=\"classification\", model=\"lr\")", ">pred = mkyz.predict(data, model, task=\"classification\")", ">mkyz.evaluate(data, pred, task=\"classification\")", "=accuracy 0.950   f1 0.949   precision 0.950   recall 0.950"],
       True: [">data = mkyz.prepare_data(", "+  \"tumors.csv\", target_column=\"target\")", "569 rows. 171 outliers removed.", "318 train, 80 test.", ">model = mkyz.train(data,", "+  task=\"classification\", model=\"lr\")", ">pred = mkyz.predict(data, model,", "+  task=\"classification\")", ">mkyz.evaluate(data, pred,", "+  task=\"classification\")", "=accuracy 0.950   f1 0.949"]}
def mkyz(m):
    W, fs, lh, x = (400, 14, 26, 24) if m else (840, 15.5, 33, 32); lines = RUN[m]; adv = .6 * fs; T = 16
    PH = len(lines) * lh + 46; o, css, at = [f'<rect width="{W}" height="{PH}" fill="{ELEV}"/>'], [], .5
    for i, l in enumerate(lines):
        y = 42 + i * lh; typed = l[0] in ">+"; s = l[1:] if l[0] in ">+=" else l
        g = (text(">", x, y, fs, DIM, "mono") if l[0] == ">" else "") + text(s, x + 2 * adv, y, fs, TEXT if l[0] in ">+=" else DIM, "monob" if l[0] == "=" else "mono")
        n = len(s) + 2; dur = n * .028 if typed else .05; a, b = at / T * 100, (at + dur) / T * 100; at += dur + (.15 if typed else .5)
        o.append(f'<clipPath id="t{i}"><rect class="t{i}" x="{x-2}" y="{y-lh*.72:.1f}" width="{n*adv+6:.1f}" height="{lh}"/></clipPath><g clip-path="url(#t{i})">{g}</g>')
        css.append(f".t{i}{{transform-origin:{x-2}px 0;animation:u{i} {T}s infinite both}}@keyframes u{i}{{0%,{a:.2f}%{{transform:scaleX(0);animation-timing-function:steps({n})}}{b:.2f}%,97%{{transform:none;animation-timing-function:step-end}}100%{{transform:scaleX(0)}}}}")
    ver = (ROOT / "scripts/mkyz_version.txt").read_text().strip()
    cap, ch = caption(m, W, PH, "mkyz", ["My Python library for machine learning.", "From raw table to scored model in four calls."], ["v" + ver, "Python", "scikit-learn"])
    return panel(W, PH + ch, "".join(o) + cap, "mkyz", "".join(css))

HEADS = {"company": "Company", "work": "Selected work", "experience": "Experience", "stack": "Stack", "activity": "Activity", "contact": "Contact"}
def head(slug, s):
    w = round(width(s, 34, "light", -.035)) + 4
    for th, c in (("dark", TEXT), ("light", BG)):
        save(f"head-{slug}-{th}", f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} 46" width="{w}" height="46" role="img"><title>{s}</title>{text(s, 0, 34, 34, c, "light", -.035)}</svg>')

JOBS = [("2024", "TÜBİTAK Space Technologies", "Computer vision intern", ["Detected objects in telescope images with a", "custom Faster R-CNN and multi-GPU training."]),
        ("2025", "Entegre Yazılım", "Software engineering intern", ["Built a medication app that reads labels by OCR", "and plans reminders with an LLM."]),
        ("2023", "Kardelen Yazılım", "Software engineering intern", ["Worked on enterprise modules in C# and .NET.", "Made database queries faster."])]
JOBS.sort(reverse=True)
def jobs(m):
    W, rh = (400, 162) if m else (840, 104); o = []
    for i, (yr, org, role, what) in enumerate(JOBS):
        y = i * rh
        if i: o.append(rule(0, y + .5, W, y + .5))
        if m:
            o.append(text(org, 24, y + 40, 21, TEXT, "sans", -.02) + text(yr, W - 24, y + 39, 14.5, DIM, "mono", 0, "end") + text(role, 24, y + 68, 16, TEXT))
            o.append("".join(text(l, 24, y + 99 + j * 23, 15.5, DIM) for j, l in enumerate(what)))
        else:
            o.append(text(yr, 40, y + 44, 14.5, DIM, "mono") + text(org, 116, y + 45, 20, TEXT, "sans", -.02) + text(role, 116, y + 72, 16, DIM))
            o.append("".join(text(l, 450, y + 45 + j * 25, 16, DIM) for j, l in enumerate(what)))
    return panel(W, rh * len(JOBS), "".join(o), "Experience")

STACK = [("languages", [("python", "Python"), ("typescript", "TypeScript"), ("javascript", "JavaScript"), ("C#", "C#"), ("go", "Go"), ("html5", "HTML"), ("css", "CSS"), ("dotnet", ".NET")]),
         ("ml_and_vision", [("pytorch", "PyTorch"), ("tensorflow", "TensorFlow"), ("scikitlearn", "scikit-learn"), ("opencv", "OpenCV"), ("numpy", "NumPy"), ("pandas", "pandas"), ("mlflow", "MLflow"), ("jupyter", "Jupyter")]),
         ("llm_and_apps", [("langgraph", "LangGraph"), ("googlegemini", "Gemini"), ("fastapi", "FastAPI"), ("streamlit", "Streamlit"), ("gradio", "Gradio"), ("react", "React"), ("astro", "Astro"), ("vite", "Vite")]),
         ("platform", [("docker", "Docker"), ("nodedotjs", "Node.js"), ("apachekafka", "Kafka"), ("mongodb", "MongoDB"), ("sqlite", "SQLite"), ("git", "Git"), ("netlify", "Netlify"), ("jira", "Jira")])]
def stack(m):
    W = 400 if m else 840; per = 4 if m else 8; tw = W / per; th = 92; o, y = [], 0
    for gi, (title, items) in enumerate(STACK):
        o.append(f'<rect y="{y}" width="{W}" height="42" fill="{ELEV}"/>' + text(title, 24, y + 27, 14.5, DIM, "mono")); y += 42
        for i, (ic, nm) in enumerate(items):
            c, r = i % per, i // per; cx = tw * c + tw / 2; ty = y + r * th
            if c == 0: o.append(rule(0, ty + .5, W, ty + .5, LINE2))
            if c: o.append(rule(tw * c + .5, ty, tw * c + .5, ty + th, LINE))
            if ic in ICONS: o.append(f'<path transform="translate({cx-14:.1f} {ty+19}) scale(1.17)" fill="{TEXT}" d="{ICONS[ic]}"/>')
            else: o.append(text(ic, cx, ty + 43, 26, TEXT, "monob", 0, "middle"))
            o.append(text(nm, cx, ty + 71, 14, DIM, "sans", 0, "middle"))
        y += th * math.ceil(len(items) / per)
        if gi < len(STACK) - 1: o.append(rule(0, y + .5, W, y + .5, LINE2))
    return panel(W, y, "".join(o), "Tech stack")

LINKS = ["email_me", "website", "linkedin", "kaggle", "youtube", "medium"]
def button(s):
    t = s + "()"; w = round(width(t, 14.5, "monob") + 36); hot = s == "email_me"
    save("link-" + s, panel(w, 44, (f'<rect width="{w}" height="44" fill="{MINT}"/>' if hot else "") + text(t, 18, 27, 14.5, BG if hot else TEXT, "monob"), t))

if __name__ == "__main__":
    both("banner", banner); both("ailayzer", company); both("stack", stack); both("experience", jobs); both("work-astro-psf", astro); both("work-mkyz", mkyz)
    for k, v in HEADS.items(): head(k, v)
    for w in WORK: both("work-" + w[0], lambda m, w=w: work(*w, m))
    for l in LINKS: button(l)
