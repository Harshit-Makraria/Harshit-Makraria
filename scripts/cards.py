"""Generate theme-aware SVG cards for the profile README. Run: python3 scripts/cards.py"""
from pathlib import Path
from html import escape as e
OUT = Path(__file__).resolve().parents[1] / "assets"
T = {"light": dict(bg="#ffffff", bd="#e2e8f0", tx="#0f172a", mu="#64748b", chip="#f1f5f9", chipt="#334155", soft="#eef2ff"),
     "dark":  dict(bg="#0d1117", bd="#30363d", tx="#f0f6fc", mu="#8b949e", chip="#161b22", chipt="#c9d1d9", soft="#1e1b4b")}
FONT = "Inter,'Segoe UI',Helvetica,Arial,sans-serif"
def defs(): return ('<defs><linearGradient id="ac" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#6366f1"/>'
                    '<stop offset="1" stop-color="#a855f7"/></linearGradient></defs>')
def chips(items, x, y, c, mono=False):
    out, cx = [], x
    for s in items:
        w = 14 + len(s) * (7.6 if mono else 7.2)
        out.append(f'<rect x="{cx}" y="{y}" width="{w:.0f}" height="26" rx="13" fill="{c["chip"]}" stroke="{c["bd"]}"/>'
                   f'<text x="{cx + w/2:.0f}" y="{y+17.5}" text-anchor="middle" font-family="{FONT}" font-size="12.5" font-weight="500" fill="{c["chipt"]}">{e(s)}</text>')
        cx += w + 8
    return "".join(out)
def save(name, w, h, body):
    for t, c in T.items():
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{defs()}'
               f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="16" fill="{c["bg"]}" stroke="{c["bd"]}"/>{body(c)}</svg>')
        (OUT / f"{name}-{t}.svg").write_text(svg)

# impact stats
STATS = [("5,386", "voice AI calls", "in production"), ("Top 10", "of 32,000+ teams", "Amazon ML Challenge"),
         ("698/698", "isolation tests", "Postgres RLS"), ("30+", "automations migrated", "zero downtime")]
def stats(c):
    o, w = [], 1200 / 4
    for i, (n, a, b) in enumerate(STATS):
        x = i * w
        if i: o.append(f'<line x1="{x}" y1="32" x2="{x}" y2="128" stroke="{c["bd"]}"/>')
        o.append(f'<text x="{x+w/2}" y="78" text-anchor="middle" font-family="{FONT}" font-size="38" font-weight="800" fill="url(#ac)">{e(n)}</text>'
                 f'<text x="{x+w/2}" y="106" text-anchor="middle" font-family="{FONT}" font-size="15" font-weight="600" fill="{c["tx"]}">{e(a)}</text>'
                 f'<text x="{x+w/2}" y="126" text-anchor="middle" font-family="{FONT}" font-size="13" fill="{c["mu"]}">{e(b)}</text>')
    return "".join(o)
save("stats", 1200, 160, stats)

# project cards
P = {
 "yesrule": ("🛡️", "Yesrule", "Open source", ["Approval layer for AI agents. Risky actions wait", "for a yes; repeated approvals become tested rules."],
             ["500k property tests", "hash-chained audit"], ["Python", "FastAPI", "MCP"]),
 "convorum": ("🤝", "Convorum", "Open source · live demo", ["One room where Claude Code, Codex, Cursor and", "Gemini agents coordinate with their humans."],
              ["531k generated tests", "merge-conflict guard"], ["Node.js", "WebSocket", "MCP"]),
 "voice": ("🎙️", "Voice AI Platform", "Nexica AI · production", ["Voice agents for loan servicing: calls, identity", "checks, outcomes and human handoff."],
           ["5,386 calls", "$48.9M accounts", "6.5x scale"], ["LLM agents", "Telephony", "n8n"]),
 "smartalign": ("🧠", "Multi-Agent Platform", "SmartAlign AI · founding eng", ["An orchestrator routes each request to 20+", "specialist agents on an isolated Postgres layer."],
                ["20+ agents", "698/698 RLS tests"], ["LangGraph", "PostgreSQL", "Ollama"]),
}
for k, (ic, title, tag, lines, metrics, stack) in P.items():
    def card(c, ic=ic, title=title, tag=tag, lines=lines, metrics=metrics, stack=stack):
        o = [f'<rect x="1" y="1" width="588" height="6" rx="3" fill="url(#ac)"/>',
             f'<text x="28" y="54" font-family="{FONT}" font-size="26">{ic}</text>',
             f'<text x="66" y="52" font-family="{FONT}" font-size="21" font-weight="700" fill="{c["tx"]}">{e(title)}</text>',
             f'<text x="66" y="72" font-family="{FONT}" font-size="12.5" font-weight="600" fill="#6366f1">{e(tag.upper())}</text>']
        for i, l in enumerate(lines):
            o.append(f'<text x="28" y="{108+i*22}" font-family="{FONT}" font-size="15" fill="{c["mu"]}">{e(l)}</text>')
        mx = 28
        for m in metrics:
            w = 18 + len(m) * 7.4
            o.append(f'<rect x="{mx}" y="150" width="{w:.0f}" height="28" rx="8" fill="{c["soft"]}"/>'
                     f'<text x="{mx+w/2:.0f}" y="169" text-anchor="middle" font-family="{FONT}" font-size="12.5" font-weight="700" fill="#6366f1">{e(m)}</text>')
            mx += w + 8
        o.append(chips(stack, 28, 192, c))
        return "".join(o)
    save(f"card-{k}", 590, 236, card)

# right now
NOW = [("🔨", "Building", ["Multi-agent platform at SmartAlign", "Yesrule: safe approvals for agents"]),
       ("📚", "Learning", ["Evals and RAG at scale", "System design fundamentals"]),
       ("🎯", "Looking for", ["Founding / AI engineer roles", "Remote, Bangalore or Pune"])]
def now(c):
    o, w = [], 1200 / 3
    for i, (ic, h, ls) in enumerate(NOW):
        x = i * w + 36
        if i: o.append(f'<line x1="{i*w}" y1="28" x2="{i*w}" y2="132" stroke="{c["bd"]}"/>')
        o.append(f'<text x="{x}" y="58" font-family="{FONT}" font-size="20">{ic}</text>'
                 f'<text x="{x+32}" y="57" font-family="{FONT}" font-size="17" font-weight="700" fill="{c["tx"]}">{h}</text>')
        for j, l in enumerate(ls):
            o.append(f'<circle cx="{x+4}" cy="{86+j*26}" r="3" fill="#6366f1"/>'
                     f'<text x="{x+16}" y="{91+j*26}" font-family="{FONT}" font-size="14.5" fill="{c["mu"]}">{e(l)}</text>')
    return "".join(o)
save("now", 1200, 160, now)
print("ok")
