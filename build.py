"""Builds three colour versions of the site mockup. Images load from the existing sites."""
from html import escape
from pathlib import Path

OUT = Path(__file__).parent / "versions"
K = "https://images.squarespace-cdn.com/content/v1/63ae18654f239c3c9d17c5b3/"
S = "https://www.susankassonsloan.com/s/"

PAINTINGS = [
    ("Red", "40 × 48 in", "Acrylic on canvas", "img/red.jpg"),
    ("Babes", "50 × 41 in", "Acrylic on canvas, copper, toys", "img/babes.jpg"),
    ("New painting", "", "Title and details to come", "img/new-1.jpg"),
    ("New painting", "", "Title and details to come", "img/new-2.jpg"),
    ("New painting", "", "Title and details to come", "img/new-3.jpg"),
    ("Stormy Weather", "58 × 54 in", "Acrylic on canvas", "img/stormy-weather.jpg"),
    ("Flow", "56 × 56 in", "Collage, acrylic on canvas", "8104e9c5-549c-4956-8c46-dcad89d013ae/IMG_3138+reduced.jpg"),
    ("Extension", "48 × 26.25 in", "Acrylic on canvas, nails", "img/extension.jpg"),
    ("Root", "36 × 36 in", "Acrylic on canvas", "img/root.jpg"),
    ("Trestle", "26 × 26 in", "Acrylic and mesh textile on canvas", "img/trestle.jpg"),
    ("A Tinge of Blue", "27 × 27 in", "Acrylic and pastel on canvas", "img/a-tinge-of-blue.jpg"),
    ("Interference", "12 × 12 in", "Acrylic, epoxy resin with pigment on canvas", "3f555e7b-e378-49c9-b3a1-a90e770437e9/IMG_5443+copy.jpeg"),
    ("Ego Sum", "12 × 12 in", "Acrylic, collage, epoxy resin with pigment on canvas", "e5d903fd-441c-4ae3-a45f-79435045b738/IMG_5051+copy.jpeg"),
    ("Mystery", "10 × 10 in", "Acrylic on canvas", "img/mystery.jpg"),
]
# id, file width, file height, then left, top, width, height of the photo inside the black bars
JEWELRY_BOXES = "724,400,600,0,0,400,600;726,400,600,0,0,400,600;727,400,600,0,0,400,600;739,400,400,0,78,400,256;740,400,400,66,0,268,400;741,400,400,0,66,400,268;742,400,400,66,19,267,381;743,400,400,66,0,268,400;744,400,400,0,72,389,262;745,400,400,67,27,266,373;746,400,400,0,66,400,268;747,400,400,0,3,400,397;748,400,400,66,0,267,400;749,400,400,66,0,268,400;750,400,400,66,0,268,400;751,400,400,0,71,400,265;752,400,400,0,66,400,268;753,400,400,66,0,268,400;754,400,400,0,66,400,268;755,400,400,66,2,268,398"
THEMES = {
    "cream": dict(frame="#000", bg="#f6f2ea", ink="#1d1a17", soft="#635b52", sig="mix-blend-mode:multiply", flip="invert(1)"),
    "black": dict(frame="#f1ece4", bg="#0d0c0b", ink="#f1ece4", soft="#a89f94", sig="mix-blend-mode:screen", flip="invert(0)"),
    "gray": dict(frame="#000", bg="#8f8c87", ink="#080807", soft="#1c1a18", sig="mix-blend-mode:multiply", flip="invert(1)"),
}

PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">
<title>Susan Kasson Sloan</title>
<link href="https://fonts.googleapis.com/css2?family=EB+Garamond:ital,wght@0,400;0,500;1,400&display=swap" rel="stylesheet">
<style>
*{margin:0;padding:0;box-sizing:border-box}
html{scroll-behavior:smooth}
body{background:@bg;color:@ink;font:400 1.3rem/1.6 "EB Garamond",Georgia,serif}
a{color:inherit;text-underline-offset:.25em}
nav{position:sticky;top:0;z-index:2;background:@bg;display:flex;gap:clamp(1rem,4vw,3rem);justify-content:center;flex-wrap:wrap;padding:1rem}
nav a{text-decoration:none;padding:.4rem 0}
nav a:hover,nav a:focus-visible{text-decoration:underline}
h1,h2,h3{font-weight:500;line-height:1.2}
header{min-height:60svh;display:grid;place-content:center;justify-items:center;text-align:center;padding:2rem}
.sig{width:min(88vw,720px);aspect-ratio:886/249;overflow:hidden;@sig}
.sig img{display:block;width:157%;margin-left:-56.6%;filter:blur(.6px) contrast(6) @flip}
header>p{margin-top:1.5rem;color:@soft}
.frame{border:3px solid @frame;padding:clamp(.6rem,3vw,2rem)}
.frame .sig{width:min(80vw,680px)}
.statement.intro{margin:3rem auto 0;padding:0}
h2{font-size:2.6rem;text-align:center;padding:6rem 1rem 2rem}
figure{min-height:100svh;display:flex;flex-direction:column;justify-content:center;align-items:center;padding:4rem 6vw;text-align:center}
figure img{max-width:100%;max-height:72svh;object-fit:contain}
figcaption{margin-top:1.5rem}
figcaption h3{font-size:2rem;font-style:italic;font-weight:400}
figcaption p{color:@soft}
.statement{max-width:58ch;margin:0 auto 4rem;padding:0 1.5rem;font-size:1.05rem;line-height:1.6}
.statement h3{font-size:1.2rem;text-align:center;margin-bottom:1rem}
.statement p{margin-bottom:.9rem}
.jewels{columns:3 260px;column-gap:2rem;max-width:1100px;margin:auto;padding:0 1.5rem}
.jewel{overflow:hidden;margin-bottom:2rem;break-inside:avoid}
.jewel img{display:block;max-width:none}
.jewel.soft img{filter:brightness(.78)}
.text{max-width:62ch;margin:auto;padding:0 1.5rem}
.text p{margin-bottom:1.2rem}
ul{list-style:none}
li{padding:.25rem 0}
.resume{text-align:center}
.resume h3{font-size:1.3rem;margin:2.5rem 0 .5rem}
.portrait{display:block;width:220px;margin:0 auto 2rem}
footer{padding:6rem 1.5rem;text-align:center}
.js figure img,.js figcaption{opacity:0;transform:translateY(24px);transition:opacity .9s ease,transform .9s ease}
.js figure.on img,.js figure.on figcaption{opacity:1;transform:none}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}.js figure img,.js figcaption{opacity:1;transform:none;transition:none}}
.kicker{text-align:center;font-weight:400;font-size:1.6rem;margin:0 0 2rem}
.places{list-style:none;margin:0 auto 4rem;padding:0 1.25rem;text-align:center;font-size:1.5rem;line-height:2.1}
.resume{font-size:1.2rem}
.boxes{max-width:760px;margin:auto;padding:0 1.25rem}
details{border:1px solid @ink;margin-bottom:1rem;font-size:1.15rem}
summary{cursor:pointer;list-style:none;display:flex;justify-content:space-between;align-items:center;gap:1rem;padding:1.1rem 1.4rem;font-size:1.5rem}
summary::-webkit-details-marker{display:none}
summary::after{content:"+";font-size:1.8rem;line-height:1}
details[open] summary::after{content:"\\2212"}
summary:focus-visible{outline:3px solid @ink;outline-offset:2px}
details ul{padding:0 1.4rem 1rem}
details h4{font-size:1.3rem;font-weight:600;padding:.5rem 1.4rem .25rem}
</style></head><body>
<nav><a href="#paintings">Paintings</a><a href="#jewelry">Jewelry</a><a href="#about">About</a><a href="#museums">Museums and shows</a><a href="#contact">Contact</a></nav>
<header>
<div class="frame"><h1 class="sig"><img src="@Simg/emotionheader.jpg" alt="Susan Kasson Sloan"></h1></div>
<p>Painter, jeweler, educator</p>
<div class="statement intro">
<h3>Artist statement</h3>
<p>My preferred way of painting is to select a limited color palette and simply apply paint to canvas. The critical part of the process is stepping back and taking time, sometimes a lot of time, to explore what I have instinctively done. Then the real work begins: where do I need to add, subtract, and alter to get to my goal of aesthetic harmony?</p>
<p>As a jeweler, I have explored the use of found objects and alternative materials in my jewelry. There are times when painting, there is a need for me to do the same to make a painting more relevant with something from my work table. I find great satisfaction in exploring the process of physically adding to the canvas.</p>
</div>
</header>
<main>
<h2 id="paintings">Paintings</h2>
@paintings
<h2 id="jewelry">Jewelry</h2>
<div class="statement">
<h3>Artist statement: jewelry</h3>
<p>In the mid-1980’s I discovered epoxy resin, a medium with unlimited design possibilities. I can add color with pigments and collage, apply gold leaf or silk screen within the layers, and make molds of any texture. After more than 25 years, I’m sure I have not reached its limitations.</p>
</div>
<div class="jewels">@jewels</div>
<h2 id="about">About me</h2>
<div class="text">
<img class="portrait" src="@K71fa3575-83a2-4985-b221-93b6b2c861a2/IMG_7995.jpg" alt="Susan Kasson Sloan">
<p>Painter, jeweler and educator in the New York City area. Born in Brooklyn, New York, she studied at the High School of Music &amp; Art, Parsons, Queens College and the Art Students League.</p>
<p>My paintings are built much the way I work in metal: I layer, scrape and file back until earlier surfaces show through. I care about structure and balance, and every mark is a decision.</p>
<p>Teaching is an important part of my work. I have taught at the 92nd Street Y, Penland, Haystack, Pratt and The Art School at the Old Church in Demarest, New Jersey. In class I encourage students to take their time and experiment with materials.</p>
</div>
<h2 id="museums">Museums and shows</h2>
@resume
</main>
<footer id="contact">
<h2>Contact and classes</h2>
<p><a href="mailto:susan@susankassonsloan.com">susan@susankassonsloan.com</a></p>
<p>Classes at The Art School at the Old Church, Demarest, New Jersey</p>
</footer>
<script>
if("IntersectionObserver" in window){
  document.documentElement.classList.add("js");
  const seen=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add("on");seen.unobserve(e.target)}}),{threshold:.15});
  document.querySelectorAll("figure").forEach(f=>seen.observe(f));
}
</script>
</body></html>
"""


# photos shot on white or pale backdrops, toned down so they do not glare
LIGHT_BACKDROP = {724, 726, 727, 740, 742, 743, 748, 749, 752}

def resume():
    """resume.txt -> one drop-down box per '## ' heading; '### ' is a subheading."""
    out, box = [], []
    for line in (Path(__file__).parent / "resume.txt").read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            if box:
                out.append("".join(box) + "</ul></details>")
            state = " open" if not out and not box else ""
            box = [f"<details{state}><summary>{escape(line[3:])}</summary><ul>"]
        elif line.startswith("### "):
            box.append(f"</ul><h4>{escape(line[4:])}</h4><ul>")
        elif line.strip():
            box.append(f"<li>{escape(line)}</li>")
    out.append("".join(box) + "</ul></details>")
    return '<div class="boxes">' + "".join(out).replace("<ul></ul>", "") + "</div>"


def build() -> None:
    OUT.mkdir(exist_ok=True)
    paintings = "\n".join(
        f'<figure><img src="{path if path.startswith('img/') else K + path + '?format=1500w'}" alt="{escape(title)}, painting">'
        f"<figcaption><h3>{escape(title)}</h3><p>{escape(medium)}{"<br>" + size if size else ""}</p></figcaption></figure>"
        for title, size, medium, path in PAINTINGS
    )
    tiles = []
    for box in JEWELRY_BOXES.split(";"):
        n, file_w, _, left, top, w, h = map(int, box.split(","))
        soft = " soft" if n in LIGHT_BACKDROP else ""
        tiles.append(
            f'<div class="jewel{soft}" style="aspect-ratio:{w}/{h}"><img src="{S}cc_images/cache_{1807000 + n}.jpg" '
            f'style="width:{file_w / w:.2%};margin:-{top / w:.2%} 0 0 -{left / w:.2%}" alt="Jewelry by Susan Kasson Sloan"></div>'
        )
    jewels = "".join(tiles)
    for name, theme in THEMES.items():
        html = PAGE.replace("@paintings", paintings).replace("@jewels", jewels).replace("@resume", resume())
        html = html.replace("@Simg", S + "img").replace("@K", K)
        for key, value in theme.items():
            html = html.replace("@" + key, value)
        (OUT / f"{name}.html").write_text(html, encoding="utf-8")
    links = "".join(
        f'<a style="display:block;padding:2rem;margin:1rem;border:1px solid #888;background:{t["bg"]};color:{t["ink"]}" href="{n}.html">{i}. {n.title()}</a>'
        for i, (n, t) in enumerate(THEMES.items(), 1)
    )
    (OUT / "index.html").write_text(
        '<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">'
        f'<title>Pick a colour</title><body style="font:2rem Georgia,serif;max-width:30rem;margin:auto;text-align:center">{links}',
        encoding="utf-8",
    )


if __name__ == "__main__":
    build()
