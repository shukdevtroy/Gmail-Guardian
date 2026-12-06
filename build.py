import re, pathlib

SITE = "https://shukdevtroy.github.io/Gmail-Guardian/"
BASE = "/Gmail-Guardian/"

PAGES = {
    "gallery":  ("Screenshots – Gmail Guardian", "Real screens from Gmail Guardian: connect, dashboard, block list and settings."),
    "features": ("Features – Gmail Guardian", "Block any sender, filter mail on arrival and wipe old mail from every Gmail folder."),
    "demo":     ("Try the demo – Gmail Guardian", "Try a pretend inbox and watch scammers vanish when you block them."),
    "how":      ("How it works – Gmail Guardian", "Four simple steps: get the app, create your key, connect Gmail, block scammers."),
    "setup":    ("Setup guide – Gmail Guardian", "Step-by-step guide to creating your own free Google key for Gmail Guardian."),
    "faq":      ("FAQ – Gmail Guardian", "Answers about safety, permissions, permanent delete and platform support."),
    "download": ("Download – Gmail Guardian", "Download the free Gmail Guardian app for Windows."),
}

src = pathlib.Path("index.html").read_text(encoding="utf-8")

# make relative files (connect.png etc.) work from inside folders
asset = re.compile(r'(src|href)="(?!https?:|//|#|data:|mailto:|/)([^"]+\.(?:png|jpg|jpeg|gif|svg|webp|ico|css|js))"')
fixed = asset.sub(lambda m: f'{m.group(1)}="{BASE}{m.group(2)}"', src)

def swap(html, pattern, new):
    return re.sub(pattern, lambda m: new, html, count=1)

urls = [SITE]
for slug, (title, desc) in PAGES.items():
    url = f"{SITE}{slug}/"
    h = fixed
    h = swap(h, r"<title>.*?</title>", f"<title>{title}</title>")
    h = swap(h, r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{desc}">')
    h = swap(h, r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{url}">')
    h = swap(h, r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{url}">')
    h = swap(h, r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{title}">')
    out = pathlib.Path(slug)
    out.mkdir(exist_ok=True)
    (out / "index.html").write_text(h, encoding="utf-8")
    urls.append(url)

sitemap = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
sitemap += [f"<url><loc>{u}</loc></url>" for u in urls]
sitemap.append("</urlset>")
pathlib.Path("sitemap.xml").write_text("\n".join(sitemap), encoding="utf-8")
print("Built", len(PAGES), "pages")
