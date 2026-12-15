"""Generate the case-study artboards for the work-grid projects that had none.
Copy uses only known facts; anything unknown is a [PLACEHOLDER]."""
import pathlib, html

root = pathlib.Path(__file__).resolve().parent.parent / 'project'
B = '/_blob/'

P = [
  dict(file='Olympic', client='Olympic Channel', kind='Pitch deck', h1a='Chase the Flame:', h1b='road to Paris 2024',
       intro='A pitch deck for Noah Media Group, built loosely around the sports on the road to the Paris 2024 Olympics.',
       hero='1c9adc739771546836f36295b251a808', hero_alt='Olympic Channel pitch deck spreads',
       facts=[('Client', 'Noah Media Group, for the Olympic Channel'), ('My role', 'Deck design'), ('Deliverables', 'Pitch deck'), ('Year', '[YEAR]')],
       brief=['Noah Media Group asked for a pitch deck for “Chase the Flame”, a proposal for the Olympic Channel on the road to Paris 2024.',
              'The deck is shaped loosely around the sports themselves. [ADD A LINE ON THE IDEA, THE AUDIENCE OR THE LOOK YOU WENT FOR.]'],
       gallery=[('84999b2e17dcb8d86ced19d6a3452412', 'More spreads from the Chase the Flame deck')], slots=['Deck spread'],
       video=None),
  dict(file='Fifa', client='FIFA World Cup 2026', kind='Pitch deck', h1a='Life Through', h1b='a Lens',
       intro='A retro, photography-led proposal for Noah Media Group’s FIFA World Cup 2026 host city filming project, coloured by FIFA’s new branding.',
       hero='cac4a9e471e45cc8746f035020ad0c7a', hero_alt='FIFA proposal deck pages',
       facts=[('Client', 'Noah Media Group, for FIFA'), ('My role', 'Deck design'), ('Deliverables', 'Proposal deck'), ('Year', '[YEAR]')],
       brief=['Noah Media Group needed a proposal deck for the FIFA World Cup 2026 host city filming project, titled “Life Through a Lens”.',
              'I gave it a retro, photography-led look, with colour taken from FIFA’s new 2026 branding. [ADD A LINE ON THE BRIEF OR WHAT THE DECK HAD TO DO.]'],
       gallery=[('edb0732b12e9b5f7039c70c2ae90796a', 'FIFA World Cup 2026 Host City Filming Project title page')], slots=['Deck spread'],
       video=None),
  dict(file='BlueLuxury', client='Blue Luxury Property', kind='Brand identity', h1a='Blue Luxury:', h1b='quiet, coastal luxury',
       intro='A rebrand, brand guidelines and website for Blue Luxury Property, which offers high-end villas in Antigua.',
       hero='5c100bdc19a0ee3344af16e424fc141c', hero_alt='Blue Luxury website on a laptop',
       facts=[('Client', 'Blue Luxury Property, Antigua'), ('My role', 'Brand identity, guidelines & web design'), ('Deliverables', 'Logo, brand guidelines, website'), ('Year', '[YEAR]')],
       brief=['Blue Luxury Property offers high-end villas in Antigua and wanted a brand that felt exclusive and sophisticated.',
              'I explored several monogram routes before settling on an interlocking B and L with a flowing script stroke, set in navy and soft Caribbean blue. [ADD A LINE ON WHAT THE OLD BRAND LACKED.]'],
       gallery=[('cc4fb7427c7ae4d1fb46026b72307bed', 'Blue Luxury logo explorations and the final mark on a hanging sign'),
                ('de8afa0f199dc021e7e00480862ea36a', 'Pages from the Blue Luxury brand guidelines: typography, colours, photography and logo use')], slots=[],
       video=None),
  dict(file='ShellCnng', client='Shell CNNG', kind='Video build', h1a='Shell CNNG:', h1b='a new ident in motion',
       intro='Storyboards and a new ident for Shell, brought to life with lively animation.',
       hero='6f5d7a67551efd1d5f2a3c79933309e4', hero_alt='Shell Energy video frames',
       facts=[('Client', 'Shell'), ('My role', 'Storyboards & animation'), ('Deliverables', 'Storyboards, ident, video'), ('Year', '[YEAR]')],
       brief=['[WHAT SHELL NEEDED: who the video was for and what it had to explain.]',
              'I storyboarded the video and designed a new ident, then animated it with lively motion to keep the message moving.'],
       gallery=[], slots=['Storyboard frames'],
       video='https://vimeo.com/901209980'),
  dict(file='ShellRng', client='Shell RNG Benefits', kind='Video production', h1a='Shell RNG:', h1b='clean, fluid motion',
       intro='A benefits video for Shell RNG, animated with clean, fluid transitions over artboards supplied by Fourleaf.',
       hero='9ad8b7447f5b4d5bbac4442b63259c6e', hero_alt='Shell RNG video frames',
       facts=[('Client', 'Shell, via Fourleaf'), ('My role', 'Animation'), ('Deliverables', 'Video'), ('Year', '[YEAR]')],
       brief=['Fourleaf supplied the artboards. My job was to animate them into the Shell RNG Benefits video.',
              'I kept the transitions clean and fluid so the story flows from one point to the next. [ADD A LINE ON WHERE THE VIDEO WAS USED.]'],
       gallery=[], slots=['Video frames'],
       video='https://vimeo.com/901197061'),
  dict(file='TokenRecovery', client='Token Recovery', kind='PowerPoint deck', h1a='Token Recovery:', h1b='dark and techy',
       intro='A PowerPoint presentation deck with a dark, techy look.',
       hero='ca94b1616c30675eee23999826e84e30', hero_alt='Token Recovery deck cover',
       facts=[('Client', 'Token Recovery'), ('My role', 'Deck design'), ('Deliverables', 'PowerPoint deck'), ('Year', '[YEAR]')],
       brief=['[WHAT TOKEN RECOVERY DOES AND WHAT THE DECK WAS FOR.]',
              'I designed the deck in PowerPoint and gave it a dark, techy look to suit the subject.'],
       gallery=[], slots=['Deck slides'],
       video=None),
  dict(file='OtGroup', client='OT Group SmartPad', kind='Conference video', h1a='OT Group:', h1b='made for the big screen',
       intro='A video for the SmartPad, storyboarded and animated with the client for a major conference, on a tight deadline.',
       hero='9b0a635930bdc51ab2e1979a9ca22b59', hero_alt='OT Group SmartPad video frames',
       facts=[('Client', 'OT Group'), ('My role', 'Storyboards & animation'), ('Deliverables', 'Conference video'), ('Year', '[YEAR]')],
       brief=['OT Group needed a video to show off the SmartPad at [CONFERENCE NAME], and the deadline was tight.',
              'I storyboarded it with the client so we agreed the story early, then animated it in time for the event.'],
       gallery=[], slots=['Storyboard frames'],
       video='https://vimeo.com/901210569'),
  dict(file='Tmc', client='TMC', kind='Interactive PDF', h1a='TMC:', h1b='the website, in a PDF',
       intro='An interactive follow-up PDF for TMC’s clients that mirrors the company’s new website.',
       hero='9e701a2488cc53e0fa9ed6ec6279ccc3', hero_alt='TMC interactive PDF pages',
       facts=[('Client', 'TMC'), ('My role', 'Interactive PDF design'), ('Deliverables', 'Interactive PDF'), ('Year', '[YEAR]')],
       brief=['TMC wanted something to send clients after a first conversation. [WHAT TMC DOES.]',
              'I designed an interactive PDF that mirrors TMC’s new website, so the follow-up feels like part of the same brand.'],
       gallery=[], slots=['PDF pages'],
       video=None),
  dict(file='Hallite', client='Hallite', kind='Sales presenter video', h1a='Hallite:', h1b='explained in motion',
       intro='An explainer-style sales presenter video for Hallite, a Michelin Group company.',
       hero='4091200e4aab80688050bd170e75f149', hero_alt='Hallite video frames',
       facts=[('Client', 'Hallite (Michelin Group)'), ('My role', 'Motion design'), ('Deliverables', 'Sales presenter video'), ('Year', '[YEAR]')],
       brief=['Hallite needed a video their sales team could present from. [WHAT THE VIDEO EXPLAINS.]',
              'I made it in an explainer style, so each point lands clearly and the presenter can talk over it.'],
       gallery=[], slots=['Video frames'],
       video='https://vimeo.com/901870105'),
]

# next-project chain: Roche -> Olympic -> ... -> Hallite -> Access Infinity
nxt = {p['file']: P[i + 1] for i, p in enumerate(P[:-1])}
WIZ = dict(file='Wizzard', client='Access Infinity', h1b='the state of market access', hero='43c1d798e75548e56915b9af7a7952f5')

e = html.escape
HEAD = '''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title} case study — Matt Mabin</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Urbanist:ital,wght@0,300;0,400;0,500;0,700;1,400&amp;display=swap" rel="stylesheet">
<style>
@keyframes rvUp{{from{{opacity:0;transform:translateY(56px)}}to{{opacity:1;transform:none}}}}
@keyframes rvImg{{from{{opacity:0;transform:scale(.9);clip-path:inset(14% 8% round 12px)}}to{{opacity:1;transform:none;clip-path:inset(0 round 0)}}}}
@keyframes hlIn{{from{{opacity:0;transform:translateY(36px)}}to{{opacity:1;transform:none}}}}
@media (prefers-reduced-motion: no-preference){{
.hl{{animation:hlIn .9s cubic-bezier(.2,.7,.2,1) both}}
@supports (animation-timeline: view()){{
.rv{{animation:rvUp linear both;animation-timeline:view();animation-range:entry 0% entry 70%}}
.rv-img{{animation:rvImg linear both;animation-timeline:view();animation-range:entry 0% cover 40%}}
}}
}}
.hl1{{animation-delay:.1s}}.hl2{{animation-delay:.25s}}.hl3{{animation-delay:.4s}}.hl4{{animation-delay:.5s}}.hl5{{animation-delay:.5s}}
body{{margin:0}}
a{{color:#d42a47}}a:hover{{color:#a81d36}}
</style>
</helmet>
'''
LABEL = 'font-size: 14px; font-weight: 700; letter-spacing: 0.06em; text-transform: uppercase; color: #d42a47'
BODY = 'margin: 0; font-size: 18px; font-weight: 300; line-height: 1.75; color: #3a4556'
H2 = 'margin: 0; font-weight: 300; font-size: clamp(36px, 4vw, 56px); line-height: 0.95; text-transform: uppercase'
PLAY = '<svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="currentColor"><path d="M8 5v14l11-7z"></path></svg>'


def page(p):
    n = nxt.get(p['file'], WIZ)
    o = [HEAD.format(title=e(p['client']))]
    o.append('<div style="font-family: \'Urbanist\', system-ui, sans-serif; color: #1d2735; background: #ffffff; min-width: 0">\n')
    o.append('''
<header style="background: #1d2735; color: #ffffff">
<nav aria-label="Main" style="max-width: 1240px; margin: 0 auto; padding: 28px 40px; display: flex; flex-wrap: wrap; gap: 24px; align-items: center; justify-content: space-between">
<a href="Main.dc.html" style="text-decoration: none; color: {{accent}}; font-weight: 700; font-size: 24px; letter-spacing: 0.06em; line-height: 0.95">MATT<br>MABIN</a>
<div style="display: flex; flex-wrap: wrap; gap: 32px; align-items: center">
<a href="Main.dc.html" style="color: #ffffff; text-decoration: none; font-size: 15px; font-weight: 500; padding: 12px 0">← All work</a>
<a href="mailto:matt.mabin@gmail.com" style="color: #1d2735; background: #ffffff; text-decoration: none; font-size: 15px; font-weight: 500; padding: 12px 22px; border-radius: 999px">Get in touch</a>
</div>
</nav>
''')
    o.append(f'''<section style="max-width: 1240px; margin: 0 auto; padding: 48px 40px 72px; display: flex; flex-direction: column; gap: 24px">
<p class="hl hl1" style="margin: 0; font-size: 18px; font-weight: 700; letter-spacing: 0.06em; text-transform: uppercase; color: #ff7a8c">{e(p['client'])} <span style="font-weight: 400; font-style: italic; letter-spacing: 0.02em; color: #ffffff">{e(p['kind'])}</span></p>
<h1 class="hl hl2" style="margin: 0; font-weight: 300; font-size: clamp(44px, 6.5vw, 96px); line-height: 1; letter-spacing: -0.02em">{e(p['h1a'])}<br><span style="font-weight: 400; font-style: italic; color: {{{{accent}}}}">{e(p['h1b'])}</span></h1>
<p class="hl hl3" style="margin: 0; max-width: 640px; font-size: 19px; font-weight: 300; line-height: 1.6; color: #d5dbe4">{e(p['intro'])}</p>
''')
    if p['video']:
        o.append(f'''<div class="hl hl4" style="display: flex; flex-wrap: wrap; gap: 16px; margin-top: 8px"><a href="{p['video']}" target="_blank" rel="noopener" style="display: inline-flex; align-items: center; gap: 10px; color: #ffffff; background: {{{{accent}}}}; text-decoration: none; font-size: 15px; font-weight: 500; padding: 14px 24px; border-radius: 999px">{PLAY}Watch the video on Vimeo</a></div>
''')
    o.append('</section>\n</header>\n')
    o.append(f'''
<div style="background: linear-gradient(#1d2735 50%, #ffffff 50%)">
<div style="max-width: 1240px; margin: 0 auto; padding: 0 40px">
<img class="hl hl5" src="{B}{p['hero']}" alt="{e(p['hero_alt'])}" style="display: block; width: 100%; aspect-ratio: 16 / 11; object-fit: cover; border-radius: 6px">
</div>
</div>
''')
    o.append('\n<section style="max-width: 1240px; margin: 0 auto; padding: 72px 40px; display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 32px; border-bottom: 1px solid #e6e8ec">\n')
    for k, v in p['facts']:
        o.append(f'<div class="rv" style="display: flex; flex-direction: column; gap: 8px"><span style="{LABEL}">{e(k)}</span><span style="font-size: 18px; font-weight: 500">{e(v)}</span></div>\n')
    o.append('</section>\n')
    o.append(f'''
<section style="max-width: 1240px; margin: 0 auto; padding: 96px 40px; display: flex; flex-wrap: wrap; gap: 64px">
<div class="rv" style="flex: 1 1 320px; min-width: 0">
<h2 style="{H2}">The <span style="font-weight: 700">brief</span></h2>
</div>
<div class="rv" style="flex: 2 1 520px; min-width: 0; display: flex; flex-direction: column; gap: 20px">
''' + ''.join(f'<p style="{BODY}">{e(t)}</p>\n' for t in p['brief']) + '</div>\n</section>\n')
    # gallery
    o.append(f'''
<section style="background: #f6f5f3">
<div style="max-width: 1240px; margin: 0 auto; padding: 96px 40px; display: flex; flex-direction: column; gap: 40px">
<h2 class="rv" style="{H2}">The <span style="font-weight: 700">work</span></h2>
''')
    for bid, alt in p['gallery']:
        o.append(f'<img class="rv-img" src="{B}{bid}" alt="{e(alt)}" style="display: block; width: 100%; aspect-ratio: 16 / 11; object-fit: cover; border-radius: 6px">\n')
    if p['slots']:
        o.append('<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(320px, 1fr)); gap: 24px">\n')
        for s in p['slots']:
            for i in (1, 2):
                o.append(f'<div data-picture-slot class="rv" style="width: 100%; aspect-ratio: 16 / 10; border-radius: 6px; background: #e9ebef; color: #5b6778; display: flex; align-items: center; justify-content: center; font-size: 15px; font-weight: 500">{e(s)} {i}</div>\n')
        o.append('</div>\n')
    o.append('</div>\n</section>\n')
    o.append(f'''
<section style="max-width: 1240px; margin: 0 auto; padding: 96px 40px; display: flex; flex-wrap: wrap; gap: 64px; align-items: flex-start">
<div class="rv" style="flex: 1 1 320px; min-width: 0">
<h2 style="{H2}">The <span style="font-weight: 700">outcome</span></h2>
</div>
<div class="rv" style="flex: 2 1 520px; min-width: 0; display: flex; flex-direction: column; gap: 20px">
<p style="{BODY}">[RESULT: e.g. whether the pitch was won, how the work was used, or what the client said.]</p>
</div>
</section>
''')
    o.append(f'''
<a href="{n['file']}.dc.html" style="display: block; text-decoration: none; color: #ffffff; background: #1d2735">
<div style="max-width: 1240px; margin: 0 auto; padding: 72px 40px; display: flex; flex-wrap: wrap; gap: 32px; align-items: center; justify-content: space-between">
<div class="rv" style="display: flex; flex-direction: column; gap: 10px">
<span style="font-size: 16px; font-weight: 700; letter-spacing: 0.06em; text-transform: uppercase; color: #ff7a8c">Next <span style="font-weight: 400; font-style: italic; text-transform: none; letter-spacing: 0; color: #ffffff">project</span></span>
<span style="font-size: clamp(30px, 4vw, 52px); font-weight: 300; line-height: 1.1">{e(n['client'])} — <span style="font-weight: 400; font-style: italic; color: {{{{accent}}}}">{e(n['h1b'])}</span></span>
</div>
<img class="rv-img" src="{B}{n['hero']}" alt="" style="width: 320px; max-width: 100%; aspect-ratio: 16 / 10; object-fit: cover; border-radius: 4px">
</div>
</a>

</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"accent":{{"editor":"color","default":"#f0405a","options":["#f0405a","#ff6a3d","#2fbfa0","#7a5cff"]}},"$preview":{{"width":1440,"height":{p.get('h', 3600)}}}}}'>
class Component extends DCLogic {{
  renderVals() {{
    return {{ accent: this.props.accent ?? '#f0405a' }};
  }}
}}
</script>
</body>
</html>
''')
    return ''.join(o)


if __name__ == '__main__':
    import json, sys
    heights = json.loads(sys.argv[1]) if len(sys.argv) > 1 else {}
    for p in P:
        p['h'] = heights.get(p['file'], 3600)
        (root / f"{p['file']}.dc.html").write_text(page(p))
    print('wrote', [p['file'] for p in P])
