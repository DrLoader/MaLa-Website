#!/usr/bin/env python3
"""Build the MaLa online help: help-src/2.0/*.md -> help/2.0/.../index.html

Run from anywhere:   python3 help-src/build_help.py
No packages needed (Python 3.8+). Writes LF files, like the rest of the site.

Source files
  help-src/2.0/index.md              -> help/2.0/index.html
  help-src/2.0/faq.md                -> help/2.0/faq/index.html
  help-src/2.0/options/<slug>.md     -> help/2.0/options/<slug>/index.html
  help-src/2.0/how-to/<slug>.md      -> help/2.0/how-to/<slug>/index.html

Each file starts with a header block, then a blank line, then the body:
  title: GUI                       (the page heading; the browser title is
                                    "MaLa Frontend :: Help - <title>")
  order: 30                        (position in the help menu)
  menu: GUI                        (optional shorter name for the menu)

The body is a small Markdown subset:
  ## Heading {#anchor}             h2, listed under "On this page"
  ### Heading {#anchor}            h3
  - item / 1. item                 lists (one level)
  | a | b |                        tables (first row is the header; the
                                    |---| row under it is optional)
  > NOTE: text                     a highlighted box ("NOTE" is the label;
                                    TIP, WARNING, IMPORTANT also work)
  **bold**  *italic*  `code`  [text](url)    inline
  [[Menu > Path]]                  an Options path, shown highlighted
  ![Caption](mame.png)             a picture on a line of its own, from
                                    help-src/2.0/images/ (copied to help/2.0/images/)
  <raw html>                       a line starting with < is passed through

The addresses are a public interface: MaLa 2.0's Help button opens
/help/2.0/options/<slug>/ - never rename or remove an options page.
"""

import html
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SRC = os.path.join(HERE, '2.0')
OUT = os.path.join(ROOT, 'help', '2.0')
BASE = '/help/2.0/'

# The slugs MaLa 2.0's Help button opens (properties.pas, MaLaHelpAddress).
# The build stops if any of them has no page.
REQUIRED_OPTION_SLUGS = [
    'mame', 'other-emulators', 'gui', 'controller', 'game-lists',
    'sounds-and-music', 'hardware', 'screens', 'backup-and-paths',
    'plugins', 'logging',
]

# The tool pages the companion tools open (Help > Online help, F1).
# These addresses are compiled into the tools; the build stops if any has no page.
REQUIRED_TOOL_SLUGS = [
    'tree', 'game-list-editor', 'layout-editor', 'attract-led',
    'mala-control', 'plugin-tester', 'multimon',
]

BOX_STYLES = {
    'NOTE': ('rgba(0,229,255,.35)', 'rgba(0,229,255,.04)', 'var(--neon-c)'),
    'TIP': ('rgba(0,255,136,.4)', 'rgba(0,255,136,.05)', 'var(--neon-g)'),
    'WARNING': ('rgba(255,68,68,.45)', 'rgba(255,68,68,.05)', 'var(--neon-r)'),
    'IMPORTANT': ('rgba(255,221,0,.35)', 'rgba(255,221,0,.04)', 'var(--neon-y)'),
}


def inline(text):
    """Escape and apply inline markup."""
    out = []
    pos = 0
    # code spans first, so nothing inside them is touched
    for m in re.finditer(r'`([^`]+)`', text):
        out.append(inline_plain(text[pos:m.start()]))
        out.append('<code>' + html.escape(m.group(1), quote=False) + '</code>')
        pos = m.end()
    out.append(inline_plain(text[pos:]))
    return ''.join(out)


def inline_plain(text):
    t = html.escape(text, quote=False)
    t = re.sub(r'\[\[(.+?)\]\]',
               lambda m: '<span class="opt-path">' +
               m.group(1).replace(' &gt; ', ' &rarr; ') + '</span>', t)
    t = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', t)
    t = re.sub(r'(?<![\w*])\*(?![\s*])([^*]+?)\*(?![\w*])', r'<em>\1</em>', t)

    def link(m):
        label, url = m.group(1), m.group(2)
        ext = url.startswith('http')
        return ('<a href="%s"%s>%s</a>' %
                (url, ' target="_blank"' if ext else '', label))
    t = re.sub(r'\[([^\]]+)\]\(([^)\s]+)\)', link, t)
    t = t.replace(' -- ', ' &ndash; ').replace("'", '&rsquo;')
    return t


def heading_id(text):
    m = re.search(r'\s*\{#([a-z0-9-]+)\}\s*$', text)
    if m:
        return text[:m.start()], m.group(1)
    slug = re.sub(r'[^a-z0-9]+', '-', text.lower()).strip('-')
    return text, slug


def convert(body):
    """Markdown subset -> (html, [(id, title)] for h2)."""
    lines = body.split('\n')
    out = []
    toc = []
    ids = set()
    i = 0
    para = []

    def flush_para():
        if para:
            out.append('<p>' + inline(' '.join(para)) + '</p>')
            para.clear()

    while i < len(lines):
        line = lines[i].rstrip()
        s = line.strip()
        if not s:
            flush_para()
            i += 1
            continue
        m = re.match(r'(#{2,3}) (.*)', s)
        if m:
            flush_para()
            level = len(m.group(1))
            text, hid = heading_id(m.group(2))
            if hid in ids:
                sys.exit('Duplicate anchor #%s' % hid)
            ids.add(hid)
            if level == 2:
                toc.append((hid, text))
            out.append('<h%d id="%s">%s</h%d>' % (level, hid, inline(text), level))
            i += 1
            continue
        im = re.fullmatch(r'!\[([^\]]*)\]\(([^)\s]+)\)', s)
        if im:
            flush_para()
            alt, src = im.group(1), im.group(2)
            if not src.startswith('/'):
                if not os.path.exists(os.path.join(SRC, 'images', src)):
                    sys.exit('Picture not found: help-src/2.0/images/' + src)
                src = BASE + 'images/' + src
            out.append('<figure class="help-shot"><img src="%s" alt="%s" loading="lazy">'
                       '<figcaption>%s</figcaption></figure>' % (src, html.escape(alt), inline(alt)))
            i += 1
            continue
        if s.startswith('<'):
            flush_para()
            out.append(s)
            i += 1
            continue
        if s.startswith('> '):
            flush_para()
            box = []
            while i < len(lines) and lines[i].strip().startswith('>'):
                box.append(lines[i].strip()[1:].strip())
                i += 1
            text = ' '.join(box)
            label = 'NOTE'
            mm = re.match(r'(NOTE|TIP|WARNING|IMPORTANT):\s*(.*)', text)
            if mm:
                label, text = mm.group(1), mm.group(2)
            border, bg, col = BOX_STYLES[label]
            out.append('<div class="info-box" style="border-color:%s;background:%s">'
                       '<span class="info-label" style="color:%s">&#9658; %s</span>%s</div>'
                       % (border, bg, col, label, inline(text)))
            continue
        if s.startswith('|'):
            flush_para()
            rows = []
            while i < len(lines) and lines[i].strip().startswith('|'):
                cells = [c.strip() for c in lines[i].strip().strip('|').split('|')]
                if not all(re.fullmatch(r':?-{3,}:?', c) for c in cells):
                    rows.append(cells)
                i += 1
            t = ['<table class="cmd-table">']
            t.append('<tr>' + ''.join('<th>%s</th>' % inline(c) for c in rows[0]) + '</tr>')
            for r in rows[1:]:
                t.append('<tr>' + ''.join('<td>%s</td>' % inline(c) for c in r) + '</tr>')
            t.append('</table>')
            out.append('\n'.join(t))
            continue
        lm = re.match(r'(- |\d+\. )', s)
        if lm:
            flush_para()
            tag = 'ul' if s.startswith('- ') else 'ol'
            items = []
            while i < len(lines):
                cur = lines[i].strip()
                mm = re.match(r'(- |\d+\. )(.*)', cur)
                if mm and (('ul' if mm.group(1) == '- ' else 'ol') == tag):
                    items.append(mm.group(2))
                elif cur and items and lines[i].startswith('  '):
                    items[-1] += ' ' + cur       # continuation line
                else:
                    break
                i += 1
            out.append('<%s>%s</%s>' % (tag, ''.join('<li>%s</li>' % inline(x) for x in items), tag))
            continue
        para.append(s)
        i += 1
    flush_para()
    return '\n'.join(out), toc


def read_page(path):
    raw = open(path, encoding='utf-8').read().replace('\r\n', '\n')
    head, _, body = raw.partition('\n\n')
    meta = {}
    for ln in head.split('\n'):
        k, _, v = ln.partition(':')
        meta[k.strip()] = v.strip()
    if 'title' not in meta:
        sys.exit('%s: no "title:" line' % path)
    return meta, body


def collect():
    pages = []
    for name in sorted(os.listdir(SRC)):
        p = os.path.join(SRC, name)
        if name.endswith('.md'):
            slug = name[:-3]
            url = BASE if slug == 'index' else BASE + slug + '/'
            pages.append((p, url, 'top'))
    od = os.path.join(SRC, 'options')
    for name in sorted(os.listdir(od)):
        if name.endswith('.md'):
            pages.append((os.path.join(od, name), BASE + 'options/' + name[:-3] + '/', 'options'))
    hd = os.path.join(SRC, 'how-to')
    if os.path.isdir(hd):
        for name in sorted(os.listdir(hd)):
            if name.endswith('.md'):
                pages.append((os.path.join(hd, name), BASE + 'how-to/' + name[:-3] + '/', 'how-to'))
    result = []
    for p, url, group in pages:
        meta, body = read_page(p)
        result.append(dict(path=p, url=url, group=group, meta=meta, body=body,
                           order=int(meta.get('order', '999'))))
    group_rank = {'top': 0, 'how-to': 1, 'options': 2}
    result.sort(key=lambda d: (group_rank[d['group']], d['order'], d['url']))
    slugs = [d['url'].split('/')[-2] for d in result if d['group'] == 'options']
    missing = [s for s in REQUIRED_OPTION_SLUGS if s not in slugs]
    if missing:
        sys.exit('No page for the Help button address(es): ' + ', '.join(missing))
    top = [d['url'].split('/')[-2] for d in result if d['group'] == 'top']
    missing = [s for s in REQUIRED_TOOL_SLUGS if s not in top]
    if missing:
        sys.exit('No page for the tool help address(es): ' + ', '.join(missing))
    return result


def render(page, pages, template):
    content, toc = convert(page['body'])
    menu = []
    menu.append('<p><a href="/getting-started.html">Getting started</a></p>')
    for d in pages:
        if d['group'] != 'top':
            continue
        name = d['meta'].get('menu', d['meta']['title'])
        cls = ' class="here"' if d is page else ''
        menu.append('<p><a href="%s"%s>%s</a></p>' % (d['url'], cls, html.escape(name)))
    if any(d['group'] == 'how-to' for d in pages):
        menu.append('<div class="help-sub">How do I...?</div>')
        for d in pages:
            if d['group'] != 'how-to':
                continue
            name = d['meta'].get('menu', d['meta']['title'])
            cls = ' class="here"' if d is page else ''
            menu.append('<p><a href="%s"%s>%s</a></p>' % (d['url'], cls, html.escape(name)))
    menu.append('<div class="help-sub">Options window</div>')
    for d in pages:
        if d['group'] != 'options':
            continue
        name = d['meta'].get('menu', d['meta']['title'])
        cls = ' class="here"' if d is page else ''
        menu.append('<p><a href="%s"%s>%s</a></p>' % (d['url'], cls, html.escape(name)))
    on_page = ''
    if toc:
        on_page = ('<div class="sidebar-section"><div class="sidebar-heading">On This Page</div><p>' +
                   '<br>'.join('<a href="#%s">%s</a>' % (hid, inline(t)) for hid, t in toc) +
                   '</p></div>')
    crumbs = '<a href="%s">MaLa 2.0 help</a>' % BASE
    if page['group'] == 'options':
        crumbs += ' &rarr; Options'
    elif page['group'] == 'how-to':
        crumbs += ' &rarr; How do I...?'
    if page['url'] == BASE:
        crumbs = 'MaLa 2.0 help'
    title = page['meta']['title']
    out = template
    for k, v in (('{{TITLE}}', html.escape(title)),
                 ('{{CRUMBS}}', crumbs),
                 ('{{MENU}}', '\n'.join(menu)),
                 ('{{ONPAGE}}', on_page),
                 ('{{CONTENT}}', content)):
        out = out.replace(k, v)
    return out


def main():
    template = open(os.path.join(HERE, 'template.html'), encoding='utf-8').read().replace('\r\n', '\n')
    pages = collect()
    imgdir = os.path.join(SRC, 'images')
    if os.path.isdir(imgdir):
        import shutil
        os.makedirs(os.path.join(OUT, 'images'), exist_ok=True)
        for name in sorted(os.listdir(imgdir)):
            shutil.copy2(os.path.join(imgdir, name), os.path.join(OUT, 'images', name))
    written = []
    for page in pages:
        rel = page['url'][len('/'):]
        target = os.path.join(ROOT, rel, 'index.html')
        os.makedirs(os.path.dirname(target), exist_ok=True)
        data = render(page, pages, template)
        with open(target, 'w', encoding='utf-8', newline='\n') as f:
            f.write(data)
        written.append(page['url'])
    print('Built %d help pages:' % len(written))
    for u in written:
        print('  ' + u)


if __name__ == '__main__':
    main()
