#!/usr/bin/env python3
"""Gera index.html e compositions/*.html do vídeo da Evolution API.

Fonte única de verdade: a lista SCENES abaixo. Para mudar texto, número ou
tempo, edite aqui e rode `python3 build.py` de novo.

Números conferidos em 20/12/2026:
- GitHub (API de busca): evolution-foundation/evolution-api, 10.400 estrelas,
  7.520 forks, último push 18/12/2026, versão 2.4.0 (package.json).
- docs.evolutionfoundation.com.br/licensing: "100% gratuita", "Sem cobrança
  em nenhum momento", tier community "sem limite de instâncias, sem limite de
  mensagens"; ativação obrigatória a partir da 2.4.0 (coleta e-mail e telefone).
- README: 9 integrações listadas; Node.js 20+ e PostgreSQL ou MySQL; conexão
  Baileys "baseada no WhatsApp Web ... pode ter limitações".
- evolutionfoundation.com.br: plataforma Evolution (outro produto), plano
  Essential R$ 297/mês.
"""
import json
import pathlib
import wave

ROOT = pathlib.Path(__file__).parent
W, H = 1080, 1920
ACCENT = "#00ffa7"
WARN = "#ffcc33"

# (id, início, duração, rótulo, número, cor do número, título, prova, fonte)
SCENES = [
    dict(id="hook", start=0.0, dur=3.0, label="Evolution API · WhatsApp",
         num="10.400", count=10400, star=True, title="estrelas no GitHub",
         proof=None, source="GitHub · 20/12/2026"),
    dict(id="gratis", start=3.0, dur=4.8, label="Preço", num="R$ 0",
         title="100% gratuita", proof=("img", "assets/img/docs-gratuita.png"),
         source="docs.evolutionfoundation.com.br"),
    dict(id="conexoes", start=7.8, dur=4.6, label="O que faz", num="2",
         title="conexões de WhatsApp", proof=("conexoes", None),
         source="README oficial · GitHub"),
    dict(id="limites", start=12.4, dur=4.0, label="Plano community", num="0",
         title="limite de mensagens", proof=("img", "assets/img/docs-limites.png"),
         source="docs.evolutionfoundation.com.br"),
    dict(id="integra", start=16.4, dur=4.5, label="Integrações", num="9",
         title="integrações nativas", proof=("chips", ["Typebot", "Chatwoot", "OpenAI",
         "Dify", "RabbitMQ", "Kafka", "SQS", "Socket.io", "S3 / MinIO"]),
         source="README oficial · GitHub"),
    dict(id="forks", start=20.9, dur=4.2, label="Comunidade", num="7.520",
         count=7520, title="forks no GitHub", proof=("big", "atualizado 18/12/2026"),
         source="GitHub · 20/12/2026"),
    dict(id="versao", start=25.1, dur=5.7, label="Atenção", warn=True, num="v2.4.0",
         title="ativação grátis obrigatória", proof=("img", "assets/img/docs-versao.png"),
         note="pede e-mail + telefone", source="docs.evolutionfoundation.com.br"),
    dict(id="servidor", start=30.8, dur=4.4, label="Você precisa", num="1",
         title="servidor próprio", proof=("servidor", ["Node.js 20+", "PostgreSQL ou MySQL"]),
         source="README oficial · GitHub"),
    dict(id="cuidado", start=35.2, dur=4.6, label="Cuidado", warn=True, num="!",
         title="modo grátis não é oficial", proof=("big", "usa o WhatsApp Web · pode ter limitações"),
         source="README oficial · GitHub"),
    dict(id="confunda", start=39.8, dur=6.0, label="Não confunda", warn=True,
         num="R$ 297", unit="/mês", title="plataforma Evolution ≠ API",
         proof=("img", "assets/img/site-preco.png"), source="evolutionfoundation.com.br"),
    dict(id="cta", start=45.8, dur=4.2, cta=True),
]
TOTAL = 50.0
VOICE_LEAD = {"hook": 0.05}  # atraso da voz dentro da cena; padrão 0.12 s


def wav_len(p):
    with wave.open(str(p)) as w:
        return w.getnframes() / w.getframerate()


BASE_CSS = f"""
#root {{ position:absolute; inset:0; overflow:hidden; font-family:Inter, sans-serif; color:#f2fff8;
  background: radial-gradient(120% 70% at 20% 15%, #0f3a2a 0%, #07120d 55%, #040906 100%); }}
.glow {{ position:absolute; width:900px; height:900px; left:-200px; top:120px; border-radius:50%;
  background: radial-gradient(circle, rgba(0,255,167,.18) 0%, rgba(0,255,167,0) 65%); }}
.label {{ position:absolute; left:120px; top:300px; padding:10px 22px; border-radius:999px;
  font-size:30px; font-weight:700; letter-spacing:.08em; text-transform:uppercase;
  background:rgba(0,255,167,.14); color:{ACCENT}; border:2px solid rgba(0,255,167,.5); }}
.label.warn {{ background:rgba(255,204,51,.14); color:{WARN}; border-color:rgba(255,204,51,.55); }}
.num {{ position:absolute; left:120px; top:372px; font-weight:900; line-height:1; letter-spacing:-.04em;
  color:{ACCENT}; white-space:nowrap; transform-origin:0% 50%; }}
.num.warn {{ color:{WARN}; }}
.num small {{ font-size:.38em; font-weight:700; letter-spacing:0; color:#f2fff8; margin-left:8px; }}
.title {{ position:absolute; left:120px; top:600px; width:660px; font-size:66px; font-weight:900;
  line-height:1.05; letter-spacing:-.02em; }}
.proof {{ position:absolute; left:120px; top:790px; width:660px; height:380px; }}
.shot {{ width:660px; border-radius:22px; overflow:hidden; border:3px solid rgba(255,255,255,.85);
  box-shadow:0 30px 80px rgba(0,0,0,.55); background:#fff; }}
.shot img {{ display:block; width:100%; height:auto; transform-origin:50% 30%; }}
.source {{ position:absolute; left:120px; top:1196px; font-size:28px; font-weight:400; opacity:.75; }}
.source b {{ font-weight:700; }}
.tag {{ position:absolute; right:-6px; top:-22px; padding:6px 14px; background:{WARN}; color:#111;
  font-size:28px; font-weight:900; letter-spacing:.06em; border-radius:8px; z-index:3; }}
.note {{ position:absolute; left:120px; top:1130px; font-size:34px; font-weight:700; color:{WARN}; }}
.chips {{ display:flex; flex-wrap:wrap; gap:16px; }}
.chip {{ padding:14px 22px; border-radius:16px; font-size:34px; font-weight:700;
  background:rgba(255,255,255,.08); border:2px solid rgba(255,255,255,.22); }}
.big {{ font-size:46px; font-weight:700; line-height:1.15; padding:28px 32px; border-radius:22px;
  background:rgba(255,255,255,.07); border:2px solid rgba(255,255,255,.2); }}
"""


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def num_size(text):
    n = len(text)
    return 230 if n <= 2 else 200 if n <= 4 else 170 if n <= 6 else 150


def proof_html(sid, proof):
    kind, val = proof
    if kind == "img":
        return (f'<div class="shot" id="{sid}-shot"><img id="{sid}-img" src="{val}" alt="Print real"></div>')
    if kind == "chips":
        chips = "".join(f'<div class="chip">{esc(c)}</div>' for c in val)
        return f'<div class="chips" id="{sid}-chips">{chips}</div>'
    if kind == "big":
        return f'<div class="big" id="{sid}-big">{esc(val)}</div>'
    if kind == "conexoes":
        return f"""<div class="tag">ILUSTRATIVO</div>
<svg id="{sid}-svg" width="660" height="380" viewBox="0 0 660 380">
  <rect x="10" y="20" width="300" height="150" rx="22" fill="rgba(255,255,255,.08)" stroke="rgba(255,255,255,.35)" stroke-width="3"/>
  <text x="160" y="85" text-anchor="middle" font-family="Inter" font-weight="900" font-size="38" fill="#f2fff8">WhatsApp Web</text>
  <text x="160" y="132" text-anchor="middle" font-family="Inter" font-weight="400" font-size="30" fill="#f2fff8" opacity=".75">Baileys · grátis</text>
  <rect x="350" y="20" width="300" height="150" rx="22" fill="rgba(255,255,255,.08)" stroke="rgba(255,255,255,.35)" stroke-width="3"/>
  <text x="500" y="85" text-anchor="middle" font-family="Inter" font-weight="900" font-size="38" fill="#f2fff8">API oficial</text>
  <text x="500" y="132" text-anchor="middle" font-family="Inter" font-weight="400" font-size="30" fill="#f2fff8" opacity=".75">Meta · pode cobrar</text>
  <path id="{sid}-l1" d="M160 170 L330 270" pathLength="100" stroke="{ACCENT}" stroke-width="6" fill="none" style="stroke-dasharray:100 120;stroke-dashoffset:110"/>
  <path id="{sid}-l2" d="M500 170 L330 270" pathLength="100" stroke="{ACCENT}" stroke-width="6" fill="none" style="stroke-dasharray:100 120;stroke-dashoffset:110"/>
  <rect x="180" y="270" width="300" height="96" rx="48" fill="{ACCENT}"/>
  <text x="330" y="332" text-anchor="middle" font-family="Inter" font-weight="900" font-size="36" fill="#04140d">seu sistema</text>
</svg>"""
    if kind == "servidor":
        chips = "".join(f'<div class="chip">{esc(c)}</div>' for c in val)
        racks = "".join(
            f'<rect x="20" y="{20 + i * 78}" width="200" height="64" rx="12" fill="rgba(255,255,255,.1)" stroke="rgba(255,255,255,.4)" stroke-width="3"/>'
            f'<circle cx="52" cy="{52 + i * 78}" r="9" fill="{ACCENT}"/>'
            f'<rect x="80" y="{46 + i * 78}" width="110" height="12" rx="6" fill="rgba(255,255,255,.35)"/>'
            for i in range(3))
        return f"""<div class="tag">ILUSTRATIVO</div>
<div style="display:flex;gap:30px;align-items:center">
<svg id="{sid}-svg" width="240" height="260" viewBox="0 0 240 260">{racks}</svg>
<div class="chips" id="{sid}-chips" style="flex-direction:column;align-items:flex-start">{chips}</div>
</div>"""
    raise ValueError(kind)


def scene_html(s):
    sid, dur = s["id"], s["dur"]
    if s.get("cta"):
        return f"""<template>
<style>{BASE_CSS}
#{sid}-ask {{ position:absolute; left:120px; top:470px; font-size:110px; font-weight:900; letter-spacing:-.03em; }}
#{sid}-word {{ position:absolute; left:120px; top:600px; font-size:116px; font-weight:900; letter-spacing:-.04em;
  color:#04140d; background:{ACCENT}; padding:10px 30px 18px; border-radius:28px; transform-origin:30% 50%; }}
#{sid}-sub {{ position:absolute; left:120px; top:860px; font-size:56px; font-weight:700; line-height:1.15; width:660px; }}
</style>
<div id="root" data-composition-id="{sid}" data-width="{W}" data-height="{H}">
  <div class="glow" id="{sid}-glow"></div>
  <div class="label" id="{sid}-label">Quer o link?</div>
  <div id="{sid}-ask">Comenta</div>
  <div id="{sid}-word">WHATSAPP</div>
  <div id="{sid}-sub">e recebe o link<br>do GitHub</div>
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
tl.fromTo("#{sid}-label", {{opacity:0, y:20}}, {{opacity:1, y:0, duration:.25, ease:"power3.out"}}, .05);
tl.fromTo("#{sid}-ask", {{opacity:0, y:40}}, {{opacity:1, y:0, duration:.3, ease:"power3.out"}}, .1);
tl.fromTo("#{sid}-word", {{opacity:0, scale:.6}}, {{opacity:1, scale:1, duration:.4, ease:"back.out(2)"}}, .35);
tl.fromTo("#{sid}-sub", {{opacity:0, y:30}}, {{opacity:1, y:0, duration:.3, ease:"power3.out"}}, .7);
tl.to("#{sid}-word", {{scale:1.05, duration:.35, ease:"sine.inOut", yoyo:true, repeat:3}}, 1.3);
tl.fromTo("#{sid}-glow", {{x:0, y:0}}, {{x:160, y:220, duration:{dur}, ease:"none"}}, 0);
window.__timelines["{sid}"] = tl;
</script>
</template>
"""
    warn = " warn" if s.get("warn") else ""
    unit = f'<small>{esc(s["unit"])}</small>' if s.get("unit") else ""
    star = ""
    if s.get("star"):
        star = (f'<svg id="{sid}-star" width="140" height="140" viewBox="0 0 24 24" style="position:absolute;left:800px;top:395px">'
                f'<path d="M12 2l3.1 6.3 6.9 1-5 4.9 1.2 6.9L12 17.8 5.8 21.1 7 14.2 2 9.3l6.9-1z" fill="{ACCENT}"/></svg>')
    proof = ""
    if s.get("proof"):
        proof = f'<div class="proof" id="{sid}-proof">{proof_html(sid, s["proof"])}</div>'
    note = f'<div class="note" id="{sid}-note">{esc(s["note"])}</div>' if s.get("note") else ""
    hook = sid == "hook"
    sub = ""
    if hook:
        sub = f'<div class="big" id="{sid}-big" style="position:absolute;left:120px;top:800px;width:660px">API grátis para<br>automatizar o WhatsApp</div>'

    js = [f'const tl = gsap.timeline({{ paused: true }});']
    if hook:  # frame 0 já mostra tudo: é a capa e o gancho
        js.append(f'tl.fromTo("#{sid}-num", {{scale:1.12}}, {{scale:1, duration:.5, ease:"power3.out"}}, 0);')
        js.append(f'tl.fromTo("#{sid}-star", {{rotation:-25, scale:.8}}, {{rotation:0, scale:1, duration:.6, ease:"back.out(2)"}}, 0);')
        js.append(f'tl.fromTo("#{sid}-big", {{y:0}}, {{y:-10, duration:2.5, ease:"sine.inOut"}}, .3);')
    else:
        js.append(f'tl.fromTo("#{sid}-label", {{opacity:0, y:20}}, {{opacity:1, y:0, duration:.25, ease:"power3.out"}}, .05);')
        js.append(f'tl.fromTo("#{sid}-num", {{opacity:0, scale:.7}}, {{opacity:1, scale:1, duration:.4, ease:"back.out(1.8)"}}, .1);')
        if s.get("count"):
            js.append(f'const c = {{v:0}}; const el = document.querySelector("#{sid}-num span");'
                      f'tl.fromTo(c, {{v:0}}, {{v:{s["count"]}, duration:.9, ease:"power2.out", onUpdate:()=>{{el.textContent=Math.round(c.v).toLocaleString("pt-BR")}}}}, .1);')
        js.append(f'tl.fromTo("#{sid}-title", {{opacity:0, y:30}}, {{opacity:1, y:0, duration:.3, ease:"power3.out"}}, .3);')
    if s.get("proof"):
        js.append(f'tl.fromTo("#{sid}-proof", {{opacity:0, y:60}}, {{opacity:1, y:0, duration:.4, ease:"power3.out"}}, .45);')
        if s["proof"][0] == "img":
            js.append(f'tl.fromTo("#{sid}-img", {{scale:1}}, {{scale:1.05, duration:{dur - 0.6:.2f}, ease:"none"}}, .5);')
        if s["proof"][0] == "conexoes":
            js.append(f'tl.to(["#{sid}-l1","#{sid}-l2"], {{strokeDashoffset:0, autoRound:false, duration:.5, ease:"power2.out"}}, .9);')
        if s["proof"][0] in ("chips",):
            js.append(f'tl.fromTo("#{sid}-chips .chip", {{opacity:0, y:20}}, {{opacity:1, y:0, duration:.2, stagger:.08}}, .55);')
    if note:
        js.append(f'tl.fromTo("#{sid}-note", {{opacity:0, x:-20}}, {{opacity:1, x:0, duration:.3}}, 1.2);')
    js.append(f'tl.fromTo("#{sid}-source", {{opacity:0}}, {{opacity:.75, duration:.3}}, .6);' if not hook else "")
    js.append(f'tl.fromTo("#{sid}-glow", {{x:0, y:0}}, {{x:160, y:220, duration:{dur:.2f}, ease:"none"}}, 0);')
    js.append(f'tl.fromTo("#{sid}-title", {{x:0}}, {{x:14, duration:{dur - 0.7:.2f}, ease:"none"}}, .65);' if not hook else '')
    js.append(f'window.__timelines["{sid}"] = tl;')
    return f"""<template>
<style>{BASE_CSS}
#{sid}-num {{ font-size:{num_size(s["num"])}px; }}
</style>
<div id="root" data-composition-id="{sid}" data-width="{W}" data-height="{H}">
  <div class="glow" id="{sid}-glow"></div>
  <div class="label{warn}" id="{sid}-label">{esc(s["label"])}</div>
  <div class="num{warn}" id="{sid}-num"><span>{esc(s["num"])}</span>{unit}</div>
  {star}
  <div class="title" id="{sid}-title">{esc(s["title"])}</div>
  {proof}{sub}{note}
  <div class="source" id="{sid}-source">Fonte: <b>{esc(s["source"])}</b></div>
</div>
<script>
{chr(10).join(j for j in js if j)}
</script>
</template>
"""


def main():
    comp = ROOT / "compositions"
    comp.mkdir(exist_ok=True)
    hosts, audio = [], []
    voice_ids = ["h"] + [f"s{i}" for i in range(1, 11)]
    for i, s in enumerate(SCENES):
        (comp / f"{s['id']}.html").write_text(scene_html(s), encoding="utf-8")
        hosts.append(
            f'<div id="{s["id"]}" class="clip" data-composition-id="{s["id"]}" data-composition-src="compositions/{s["id"]}.html" '
            f'data-start="{s["start"]}" data-duration="{s["dur"]}" data-track-index="1" data-track-kind="graphics" '
            f'data-width="{W}" data-height="{H}"></div>')
        vid = voice_ids[i]
        vlen = wav_len(ROOT / f"assets/voice/{vid}.wav")
        vstart = round(s["start"] + VOICE_LEAD.get(s["id"], 0.12), 2)
        assert vstart + vlen <= s["start"] + s["dur"] + 0.01, (s["id"], vstart + vlen, s["start"] + s["dur"])
        audio.append(f'<audio id="voz-{vid}" class="clip" src="assets/voice/{vid}.wav" data-start="{vstart}" '
                     f'data-duration="{vlen:.3f}" data-track-index="2" data-volume="1"></audio>')
        if i > 0:  # som no corte
            sfx = "pop" if s.get("cta") else "whoosh-short"
            audio.append(f'<audio id="sfx-{s["id"]}" class="clip" src="assets/sfx/{sfx}.mp3" data-start="{max(s["start"] - 0.08, 0):.2f}" '
                         f'data-duration="0.6" data-track-index="3" data-volume="0.35"></audio>')
    audio.append('<audio id="sfx-hook" class="clip" src="assets/sfx/impact-bass-1.mp3" data-start="0" data-duration="1.2" data-track-index="3" data-volume="0.5"></audio>')
    index = f"""<!doctype html>
<html lang="pt-BR">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <script src="assets/vendor/gsap.min.js"></script>
    <style>
      * {{ margin:0; padding:0; box-sizing:border-box; }}
      html, body {{ margin:0; width:{W}px; height:{H}px; overflow:hidden; background:#040906; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="{W}" data-height="{H}">
      {chr(10) + '      '.join(hosts)}
      {chr(10) + '      '.join(audio)}
    </div>
    <script>
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
"""
    (ROOT / "index.html").write_text(index, encoding="utf-8")
    total = sum(s["dur"] for s in SCENES)
    print("cenas:", len(SCENES), "soma:", round(total, 2), "CTA em", SCENES[-1]["start"], f"({SCENES[-1]['start'] / TOTAL:.0%})")


if __name__ == "__main__":
    main()
