"""Translated copies of the built English site.

build.py writes the English pages into site/. This module then
  1. splits every English page into text segments (a heading, a paragraph, a list item, a button label,
     an alt text...), keeping inline markup such as <span class="accent"> inside the segment;
  2. for each language, looks each segment up in translations/<lang>.json and writes the translated
     page to site/<lang>/<same path>;
  3. fills in the language switcher on every page and adds hreflang links.

A segment with no translation stays in English, and is listed in translations/missing-<lang>.json,
so after changing English copy, translate the entries in that file and add them to <lang>.json.
"""
import json
import os
import re
from html.parser import HTMLParser
from pathlib import Path

LANGS = [  # (folder, html lang, label)
    ("", "en-GB", "English"),
    ("zh", "zh-Hans", "中文"),
    ("ja", "ja", "日本語"),
    ("ar", "ar", "العربية"),
]
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
INLINE = {"a", "span", "b", "strong", "em", "i", "br", "mark", "small", "sup", "sub", "abbr", "code", "time",
          "q", "s", "u", "svg", "label"}
SKIP = {"script", "style", "svg", "noscript"}
ATTRS = ("alt", "title", "aria-label", "placeholder")
META_NAMES = {"description", "og:title", "og:description"}
LETTER = re.compile(r"[A-Za-z]")
WS = re.compile(r"\s+")


class Node:
    __slots__ = ("tag", "start", "children", "end")

    def __init__(self, tag, start):
        self.tag, self.start, self.children, self.end = tag, start, [], ""


class Text(str):
    pass


class Tree(HTMLParser):
    def __init__(self, src):
        super().__init__(convert_charrefs=False)
        self.root = Node(None, "")
        self.stack = [self.root]
        self.feed(src)
        self.close()

    def _add(self, x):
        self.stack[-1].children.append(x)

    def handle_starttag(self, tag, attrs):
        n = Node(tag, self.get_starttag_text())
        self._add(n)
        if tag not in VOID:
            self.stack.append(n)

    def handle_startendtag(self, tag, attrs):
        self._add(Node(tag, self.get_starttag_text()))

    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, 0, -1):
            if self.stack[i].tag == tag:
                self.stack[i].end = f"</{tag}>"
                del self.stack[i:]
                return

    def handle_data(self, d):
        self._add(Text(d))

    def handle_entityref(self, name):
        self._add(Text(f"&{name};"))

    def handle_charref(self, name):
        self._add(Text(f"&#{name};"))

    def handle_comment(self, d):
        self._add(f"<!--{d}-->")

    def handle_decl(self, d):
        self._add(f"<!{d}>")

    def unknown_decl(self, d):
        self._add(f"<![{d}]>")


def ser(x):
    if isinstance(x, str):
        return x
    return x.start + "".join(ser(c) for c in x.children) + x.end


def has_text(x):
    if isinstance(x, Text):
        return bool(LETTER.search(x))
    if isinstance(x, str) or x.tag in SKIP:
        return False
    return any(has_text(c) for c in x.children)


def inline_only(x):
    if isinstance(x, str):
        return True
    if x.tag == "svg":
        return True
    return x.tag in INLINE and all(inline_only(c) for c in x.children)


def skipped(n):
    s = n.start
    return n.tag in SKIP or 'translate="no"' in s or 'class="langbar' in s


def run_key(run):
    """The segment's lookup key: its HTML with each inline element written as <tagN>...</tagN>
    (N counts elements in order) and each <svg> as <svgN/>, so links that differ only by folder depth
    share one key. Returns the key, the original start tags by N, and the raw HTML."""
    starts = {}

    def k(x):
        if isinstance(x, str):
            return x
        starts[len(starts) + 1] = ser(x) if x.tag == "svg" or x.tag in VOID else x.start
        n = len(starts)
        if x.tag == "svg":
            return f"<svg{n}/>"
        if x.tag in VOID:
            return f"<{x.tag}{n}/>"
        return f"<{x.tag}{n}>" + "".join(k(c) for c in x.children) + f"</{x.tag}{n}>"
    raw = "".join(ser(x) for x in run)
    return WS.sub(" ", "".join(k(x) for x in run)).strip(), starts, raw


TOKEN = re.compile(r"<(/?)([a-z]+)(\d+)(/?)>")


def unkey(t, starts):
    def r(m):
        close, tag, n, void = m.groups()
        st = starts.get(int(n))
        if st is None:
            return m.group(0)
        if close:
            return f"</{tag}>"
        return st
    return TOKEN.sub(r, t)


def segments(node, out):
    """Collect (parent, start index, end index) runs of inline content that carry text. A run whose
    own text is only spaces (e.g. a row of links) is split into its elements."""
    if isinstance(node, str) or skipped(node):
        return
    kids = node.children
    i = 0
    while i < len(kids):
        if inline_only(kids[i]):
            j = i
            while j < len(kids) and inline_only(kids[j]):
                j += 1
            run = kids[i:j]
            if any(has_text(x) for x in run):
                own = any(isinstance(x, Text) and LETTER.search(x) for x in run)
                if own:
                    out.append((node, i, j))
                else:
                    for x in run:
                        if isinstance(x, Node) and x.tag != "svg":
                            segments(x, out)
            i = j
        else:
            segments(kids[i], out)
            i += 1


ATTR_RE = re.compile(r'(\s(?:%s)=")([^"]*)(")' % "|".join(ATTRS))


def attr_texts(start):
    return [m.group(2) for m in ATTR_RE.finditer(start) if LETTER.search(m.group(2))]


def meta_text(n):
    if n.tag != "meta":
        return None
    m = re.search(r'(?:name|property)="([^"]+)"', n.start)
    if m and m.group(1) in META_NAMES:
        c = re.search(r'content="([^"]*)"', n.start)
        return c.group(1) if c else None
    return None


def walk(node):
    yield node
    if not isinstance(node, str):
        for c in node.children:
            yield from walk(c)


def collect(src):
    """All translatable strings of one page, in page order."""
    tree = Tree(src).root
    found = []
    runs = []
    segments(tree, runs)
    for parent, i, j in runs:
        found.append(run_key(parent.children[i:j])[0])
    for n in walk(tree):
        if isinstance(n, Node) and n.start and not skipped(n):
            found += attr_texts(n.start)
            mt = meta_text(n)
            if mt and LETTER.search(mt):
                found.append(mt)
    return found


# ---------- links ----------
EXTERNAL = re.compile(r"^(?:[a-z]+:|//|#|/|\{)", re.I)


def fix_url(u):
    """In a page one folder deeper, links to other pages still work (the folder mirrors the site),
    but links to files (images, CSS, PDFs) must go up one level."""
    if not u or EXTERNAL.match(u):
        return u
    path = u.split("#")[0].split("?")[0]
    if path.endswith(".html") or path == "":
        return u
    return "../" + u


def fix_start(start):
    start = re.sub(r'(\s(?:href|src|poster)=")([^"]*)(")', lambda m: m.group(1) + fix_url(m.group(2)) + m.group(3), start)
    start = re.sub(r"url\((['\"]?)([^'\")]+)\1\)", lambda m: f"url({m.group(1)}{fix_url(m.group(2))}{m.group(1)})", start)
    return start


def translate_page(src, table, missing, lang, html_lang, site_url, rel):
    tree = Tree(src).root
    runs = []
    segments(tree, runs)
    # replace runs from the end of each parent so indexes stay valid
    for parent, i, j in sorted(runs, key=lambda r: (id(r[0]), -r[1])):
        key, starts, raw = run_key(parent.children[i:j])
        t = table.get(key)
        if t is None:
            missing.setdefault(key, None)
            continue
        lead = raw[:len(raw) - len(raw.lstrip())]
        trail = raw[len(raw.rstrip()):]
        parent.children[i:j] = [Text(lead + unkey(t, starts) + trail)]
    for n in walk(tree):
        if not isinstance(n, Node) or not n.start:
            continue
        s = n.start
        if not skipped(n):
            def tr(m):
                v = m.group(2)
                if not LETTER.search(v):
                    return m.group(0)
                t = table.get(v)
                if t is None:
                    missing.setdefault(v, None)
                    return m.group(0)
                return m.group(1) + t.replace('"', "&quot;") + m.group(3)
            s = ATTR_RE.sub(tr, s)
            mt = meta_text(n)
            if mt and LETTER.search(mt):
                t = table.get(mt)
                if t is None:
                    missing.setdefault(mt, None)
                else:
                    s = s.replace(f'content="{mt}"', f'content="{t.replace(chr(34), "&quot;")}"')
        if n.tag == "html":
            s = s.replace('lang="en-GB"', f'lang="{html_lang}"' + (' dir="rtl"' if lang == "ar" else ""))
        if n.tag in ("link", "meta") and ('rel="canonical"' in s or 'property="og:url"' in s):
            s = s.replace(f"{site_url}/", f"{site_url}/{lang}/", 1)
        if n.tag == "style":
            n.children = [Text(re.sub(r"url\((['\"]?)([^'\")]+)\1\)",
                                      lambda m: f"url({m.group(1)}{fix_url(m.group(2))}{m.group(1)})", c))
                          if isinstance(c, str) else c for c in n.children]
        n.start = fix_start(s)
    return ser(tree)


def langbar(rel, lang):
    """Language links for the page at site/<lang>/<rel> (lang "" for English)."""
    here = os.path.dirname(os.path.join(lang, rel)) if lang else os.path.dirname(rel)
    parts = []
    for folder, hl, label in LANGS:
        target = os.path.join(folder, rel) if folder else rel
        href = os.path.relpath(target, here or ".").replace(os.sep, "/")
        on = ' class="on" aria-current="page"' if folder == lang else ""
        parts.append(f'<a href="{href}" lang="{hl}" hreflang="{hl}"{on}>{label}</a>')
    return '<span class="sep" aria-hidden="true">|</span>'.join(parts)


def alternates(rel, site_url):
    page = "" if rel == "index.html" else rel
    links = [f'<link rel="alternate" hreflang="{hl}" href="{site_url}/{folder + "/" if folder else ""}{page}">'
             for folder, hl, _ in LANGS]
    links.append(f'<link rel="alternate" hreflang="x-default" href="{site_url}/{page}">')
    return "\n".join(links)


AUTO = """<script>
/* First visit from outside the site: open the page in the browser's language (zh, ja or ar).
   Not when moving around the site (so choosing English sticks), not for search engines,
   and not with ?lang=en in the address. No cookies are used. */
(function () {
  try {
    var r = document.referrer, t = %s;
    if (r && r.split('/')[2] === location.host) return;
    if (/[?&]lang=en\\b/.test(location.search) || /bot|crawl|spider|slurp|baidu|yandex|bing|google/i.test(navigator.userAgent)) return;
    var l = ((navigator.languages && navigator.languages[0]) || navigator.language || '').toLowerCase().slice(0, 2);
    if (t[l]) location.replace(t[l] + location.search + location.hash);
  } catch (e) {}
})();
</script>"""


def auto_redirect(rel):
    here = os.path.dirname(rel) or "."
    t = {f: os.path.relpath(os.path.join(f, rel), here).replace(os.sep, "/") for f, _, _ in LANGS[1:]}
    return AUTO % json.dumps(t)


def finish(src, rel, lang, site_url):
    if not lang and rel != "404.html":
        src = src.replace('<meta name="viewport"', auto_redirect(rel) + '\n<meta name="viewport"', 1)
    src = src.replace("<!--LANGBAR-->", langbar(rel, lang))
    if rel != "404.html":
        src = src.replace("</head>", alternates(rel, site_url) + "\n</head>", 1)
    return src


def build(out, root, site_url):
    out, root = Path(out), Path(root)
    tdir = root / "translations"
    tdir.mkdir(exist_ok=True)
    pages = sorted(p for p in out.rglob("*.html"))
    english = {p.relative_to(out).as_posix(): p.read_text(encoding="utf-8") for p in pages}
    # every string of the English site, for the translators
    order = {}
    for rel, src in english.items():
        for s in collect(src):
            order.setdefault(s, None)
    (tdir / "source-en.json").write_text(json.dumps(list(order), ensure_ascii=False, indent=1), encoding="utf-8")
    report = []
    for folder, hl, _ in LANGS[1:]:
        f = tdir / f"{folder}.json"
        table = json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}
        missing = {}
        for rel, src in english.items():
            html = translate_page(src, table, missing, folder, hl, site_url, rel)
            dest = out / folder / rel
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(finish(html, rel, folder, site_url), encoding="utf-8")
        mf = tdir / f"missing-{folder}.json"
        if missing:
            mf.write_text(json.dumps(list(missing), ensure_ascii=False, indent=1), encoding="utf-8")
        elif mf.exists():
            mf.unlink()
        report.append(f"{folder}: {len(missing)} untranslated")
    for rel, src in english.items():
        (out / rel).write_text(finish(src, rel, "", site_url), encoding="utf-8")
    return report
