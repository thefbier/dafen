#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""规格表与作品图录模块，供 build.py 调用。"""

import io
import json
import os

ROOT = os.path.dirname(os.path.abspath(__file__))
with io.open(os.path.join(ROOT, 'catalog.json'), encoding='utf-8') as _f:
    CATALOG = json.load(_f)['items']


def _esc(s):
    return (str(s).replace('&', '&amp;').replace('<', '&lt;')
            .replace('>', '&gt;').replace('"', '&quot;'))


def _pick(attrs, zh, en):
    return ('<button type="button" class="pick-btn" data-brief-add '
            'data-id="%s" data-zh="%s" data-en="%s" data-cm="%s" data-in="%s" '
            'data-process="%s" data-scene="%s" data-label="%s" data-img="%s" '
            'data-url="%s" data-pick-text="%s">%s</button>' % (
                _esc(attrs.get('id', '')), _esc(attrs.get('zh', '')), _esc(attrs.get('en', '')),
                _esc(attrs.get('cm', '')), _esc(attrs.get('in', '')),
                _esc(attrs.get('process', 'hand')), _esc(attrs.get('space', '')),
                _esc(attrs.get('label', '')), _esc(attrs.get('img', '')),
                _esc(attrs.get('url', '')), _esc(zh if zh else en), _esc(zh if zh else en)))


DETAIL_SIZES = [
    ('30×40', '12×16'), ('40×50', '16×20'), ('50×70', '20×28'),
    ('60×90', '24×36'), ('80×120', '32×48'), ('90×120', '36×48'),
]

PROCESS_KEYS = [('print', '纯打印 / 微喷', 'Pure print / giclée'),
                ('print_hand', '印+画', 'Print + hand'),
                ('hand', '纯手绘', 'Hand-painted'),
                ('original', '原创定制', 'Original commission')]


# 1 in = 2.54 cm；下列为行业常用规格与近似对应
SIZE_PAIRS = [
    ('30×40', '12×16', 'residential', '小幅 / 零售、样板间、连画'),
    ('40×50', '16×20', 'portrait', '肖像、礼品、桌面与玄关'),
    ('40×60', '16×24', 'residential', '竖幅装饰、床头、走廊'),
    ('50×60', '20×24', 'hotel', '客房小幅、公寓配画'),
    ('50×70', '20×28', 'hotel', '酒店客房主规格、批量工程'),
    ('60×80', '24×32', 'residential', '客厅、餐厅、套房主墙'),
    ('60×90', '24×36', 'hotel', '酒店客房与连锁标准规格'),
    ('70×100', '28×40', 'hotel', '大堂、宴会厅、竖幅端景'),
    ('80×100', '32×40', 'residential', '客厅主画、商业空间'),
    ('80×120', '32×48', 'hotel', '酒店大堂、公共空间、横幅'),
    ('90×120', '36×48', 'hotel', '大堂与主背景墙'),
    ('100×120', '40×48', 'hotel', '大幅墙面、双拼组合'),
    ('100×150', '40×60', 'hotel', '度假酒店、大堂横幅'),
    ('120×160', '48×64', 'hotel', '整面墙主画、商业大堂'),
    ('120×180', '48×72', 'hotel', '超大规格、分体打包发运'),
    ('150×200', '60×80', 'hotel', '大堂巨幅、木箱独立发运'),
]

SIZE_USE_EN = [
    'Small retail / showroom / diptych',
    'Portrait / gift / entryway',
    'Vertical decor / headboard',
    'Guestroom accent / apartment',
    'Hotel guestroom standard',
    'Living room / suite wall',
    'Hotel & chain standard',
    'Lobby / vertical focal wall',
    'Living room / commercial',
    'Hotel lobby / wide wall',
    'Feature wall / lobby',
    'Large wall / paired set',
    'Resort lobby / wide panorama',
    'Full wall / hotel lobby',
    'Statement piece / crated',
    'Grand lobby / single crate',
]

INCH_STANDARDS = [
    ('8×10 in', '20×25 cm', 'Small frame / gift / shelf'),
    ('11×14 in', '28×36 cm', 'Guestroom accent / retail'),
    ('12×16 in', '30×40 cm', 'Standard retail / small wall'),
    ('16×20 in', '40×50 cm', 'Guestroom & portrait standard'),
    ('16×24 in', '40×60 cm', 'Vertical hallway / headboard'),
    ('18×24 in', '45×60 cm', 'Hotel room set'),
    ('20×24 in', '50×60 cm', 'Hospitality & apartment'),
    ('20×30 in', '50×75 cm', 'US hospitality standard'),
    ('24×36 in', '60×90 cm', 'Hotel / chain standard'),
    ('30×40 in', '75×100 cm', 'Suite / restaurant'),
    ('36×48 in', '90×120 cm', 'Lobby & feature wall'),
    ('40×60 in', '100×150 cm', 'Large hotel lobby'),
    ('48×72 in', '120×180 cm', 'Statement piece, crated'),
]

BATCH_ZH = [
    ('打样 / 单幅', '1–3 幅', '先定笔触等级与色调，批量前确认样画'),
    ('单房型 / 小批量', '10–50 幅', '同一底图与规格，统一绷框、批次色差控制'),
    ('单店客房配画', '50–200 幅', '按房型分规格，分层打包、分批交付'),
    ('连锁 / 批发备货', '200–500 幅', '多规格混款，逐幅独立包装与编号'),
    ('整店工程 / 大宗', '500 幅以上', '按楼层与区域排产，免熏蒸木箱分批发运'),
]

BATCH_EN = [
    ('Sample / single', '1–3 pcs', 'Approve brushwork grade and palette before volume'),
    ('Room type / small batch', '10–50 pcs', 'Same image and size, uniform stretching and batch tone'),
    ('Single hotel property', '50–200 pcs', 'Split by room type, layered packing, staged delivery'),
    ('Chain / wholesale stock', '200–500 pcs', 'Mixed sizes and subjects, individually wrapped and numbered'),
    ('Full property / volume', '500+ pcs', 'Scheduled by floor and zone, fumigation-free crates in shipments'),
]


def standard_sizes(lang, start=1):
    zh = lang != 'en'
    n1, n2, n3 = ('%02d' % start, '%02d' % (start + 1), '%02d' % (start + 2))
    if zh:
        cm_rows = ''.join(
            '<tr><td><b>%s cm</b></td><td>%s in</td><td>%s</td><td>%s</td></tr>' % (
                _esc(a), _esc(b), _esc(d),
                _pick({'cm': a, 'in': b, 'label': '%s cm / %s in' % (a, b), 'process': 'hand'}, '＋ 加入', ''))
            for a, b, _c, d in SIZE_PAIRS)
        in_rows = ''.join(
            '<tr><td><b>%s</b></td><td>%s</td><td>%s</td><td>%s</td></tr>' % (
                _esc(a), _esc(b), _esc(c),
                _pick({'cm': b.replace(' cm', ''), 'in': a.replace(' in', ''),
                       'label': '%s / %s' % (a, b), 'process': 'hand'}, '＋ 加入', ''))
            for a, b, c in INCH_STANDARDS)
        batch_rows = ''.join(
            '<tr><td><b>%s</b></td><td>%s</td><td>%s</td></tr>' % (_esc(a), _esc(b), _esc(c))
            for a, b, c in BATCH_ZH)
        return """
<section class="section"><div class="sec-head"><span class="num">%s</span><h2>国内常用公制规格（cm）</h2></div>
<p class="sec-lead">以下为国内酒店工程、住宅与批发备货最常下单的画布尺寸；尺寸指画面净尺寸，是否含外框在订单中另行注明。点「加入」可把该规格带入询价清单。</p>
<table><thead><tr><th>净尺寸（cm）</th><th>近似英制（in）</th><th>常见用途</th><th>选样</th></tr></thead><tbody>%s</tbody></table>
<p class="src">圆形与异形按直径或外接矩形另计；1 in = 2.54 cm，上表英制为最接近的常用画框规格。</p></section>
<section class="section"><div class="sec-head"><span class="num">%s</span><h2>海外常用英制规格（in）</h2></div>
<p class="sec-lead">欧美酒店与零售采购常按英寸报单，下列为常见画框与工程尺寸及其公制近似值，方便两边对照不下错单。</p>
<table><thead><tr><th>常用尺寸（in）</th><th>近似公制（cm）</th><th>典型场景</th><th>选样</th></tr></thead><tbody>%s</tbody></table></section>
<section class="section"><div class="sec-head"><span class="num">%s</span><h2>批量档位与交付写法</h2></div>
<p class="sec-lead">数量按楼层、房型或批次写明，避免笼统写「若干幅」造成报价口径不一致。</p>
<table><thead><tr><th>档位</th><th>常用幅数</th><th>生产与打包要点</th></tr></thead><tbody>%s</tbody></table>
<a class="cta-dark" href="/inquiry/">按规格与幅数提交需求 →</a></section>
""" % (n1, cm_rows, n2, in_rows, n3, batch_rows)
    cm_rows = ''.join(
        '<tr><td><b>%s in</b></td><td>%s cm</td><td>%s</td><td>%s</td></tr>' % (
            _esc(_b), _esc(_a), _esc(u),
            _pick({'cm': _a, 'in': _b, 'label': '%s in / %s cm' % (_b, _a), 'process': 'hand'}, '', '＋ Add'))
        for (_a, _b, _c, _d), u in zip(SIZE_PAIRS, SIZE_USE_EN))
    in_rows = ''.join(
        '<tr><td><b>%s</b></td><td>%s</td><td>%s</td><td>%s</td></tr>' % (
            _esc(a), _esc(b), _esc(c),
            _pick({'cm': b.replace(' cm', ''), 'in': a.replace(' in', ''),
                   'label': '%s / %s' % (a, b), 'process': 'hand'}, '', '＋ Add'))
        for a, b, c in INCH_STANDARDS)
    batch_rows = ''.join(
        '<tr><td><b>%s</b></td><td>%s</td><td>%s</td></tr>' % (_esc(a), _esc(b), _esc(c))
        for a, b, c in BATCH_EN)
    return """
<section class="section"><div class="sec-head"><span class="num">%s</span><h2>Standard sizes in inches</h2></div>
<p class="sec-lead">Most hotel, hospitality and retail orders in North America and Europe are specified in inches. Sizes below state canvas image area; frame inclusion is stated separately. Add any row to your shortlist.</p>
<table><thead><tr><th>Size (in)</th><th>Metric approx. (cm)</th><th>Typical application</th><th>Pick</th></tr></thead><tbody>%s</tbody></table>
<p class="src">1 in = 2.54 cm. Round, arched and custom shapes are quoted by diameter or bounding rectangle.</p></section>
<section class="section"><div class="sec-head"><span class="num">%s</span><h2>Metric ↔ inch pairs</h2></div>
<p class="sec-lead">Domestic and Asian projects often specify centimetres. Use this side-by-side list to keep purchase orders unambiguous across teams.</p>
<table><thead><tr><th>Standard (in)</th><th>Metric (cm)</th><th>Common use</th><th>Pick</th></tr></thead><tbody>%s</tbody></table></section>
<section class="section"><div class="sec-head"><span class="num">%s</span><h2>Quantity bands &amp; delivery structure</h2></div>
<p class="sec-lead">State units by floor, room type or shipment rather than a vague total. Each band changes packing, labelling and lead time.</p>
<table><thead><tr><th>Band</th><th>Units</th><th>Production &amp; packing</th></tr></thead><tbody>%s</tbody></table>
<a class="cta-dark" href="/en/inquiry/">Send your size schedule →</a></section>
""" % (n1, in_rows, n2, cm_rows, n3, batch_rows)


def catalog_url(lang, page=1):
    base = '/en/catalog/' if lang == 'en' else '/catalog/'
    return base if page <= 1 else base + 'p%d/' % page


def catalog_section(lang, page=1, per_page=20):
    zh = lang != 'en'
    topic_labels = (
        [('all', '全部'), ('landscape', '风景'), ('floral', '花卉静物'),
         ('seascape', '海景'), ('portrait', '人物肖像'), ('abstract', '抽象')]
        if zh else
        [('all', 'All'), ('landscape', 'Landscape'), ('floral', 'Floral & still life'),
         ('seascape', 'Seascape'), ('portrait', 'Portrait'), ('abstract', 'Abstract')])
    space_labels = (
        [('all', '全部空间'), ('hotel', '酒店工程'), ('residential', '住宅'), ('retail', '零售备货')]
        if zh else
        [('all', 'All spaces'), ('hotel', 'Hotel'), ('residential', 'Residential'), ('retail', 'Retail')])
    filters = []
    for key, label in topic_labels:
        filters.append('<button type="button" class="fbtn%s" data-group="topic" data-value="%s">%s</button>' % (
            ' on' if key == 'all' else '', key, _esc(label)))
    filters.append('<span class="fsep"></span>')
    for key, label in space_labels:
        filters.append('<button type="button" class="fbtn%s" data-group="space" data-value="%s">%s</button>' % (
            ' on' if key == 'all' else '', key, _esc(label)))
    total = len(CATALOG)
    pages = max(1, (total + per_page - 1) // per_page)
    page = max(1, min(page, pages))
    chunk = CATALOG[(page - 1) * per_page:page * per_page]
    cards = []
    for it in chunk:
        title = it['zh'] if zh else it['en']
        process = ({'print': '纯打印 / 微喷', 'hand': '纯手绘', 'print_hand': '印+画', 'original': '原创'}
                   if zh else {'print': 'Pure print / giclée', 'hand': 'Hand-painted',
                               'print_hand': 'Print + hand', 'original': 'Original'})[it['process']]
        detail = ('/en/catalog/%s/' if not zh else '/catalog/%s/') % it['id'].lower()
        cards.append(
            '<article class="cat-card" data-topic="%s" data-space="%s" data-process="%s">'
            '<div class="cat-img"><a class="cat-photo" href="%s" aria-label="%s"><img src="/assets/cat/%s" alt="%s" loading="lazy">'
            '<div class="cat-over"><span>%s</span><b>%s cm</b><em>%s in</em></div></a>'
            '%s</div>'
            '<div class="cat-meta"><a class="cid" href="%s">%s</a><b><a href="%s">%s</a></b><span>%s</span></div>'
            '</article>' % (
                it['topic'], it['space'], it['process'],
                detail, _esc(title), it['img'], _esc(title),
                _esc(process), _esc(it['cm']), _esc(it['in']),
                _pick({'id': it['id'], 'zh': it['zh'], 'en': it['en'], 'cm': it['cm'],
                       'in': it['in'], 'process': it['process'], 'space': it['space'],
                       'img': it['img'], 'url': detail},
                      '＋ 加入询价', '＋ Add to brief'),
                detail, it['id'], detail, _esc(title), _esc(process)))
    pager = []
    if pages > 1:
        pager.append('<nav class="cat-pager">')
        if page > 1:
            pager.append('<a href="%s">← %s</a>' % (
                catalog_url(lang, page - 1), '上一页' if zh else 'Previous'))
        for n in range(1, pages + 1):
            pager.append('<a href="%s"%s>%d</a>' % (
                catalog_url(lang, n), ' class="on"' if n == page else '', n))
        if page < pages:
            pager.append('<a href="%s">%s →</a>' % (
                catalog_url(lang, page + 1), '下一页' if zh else 'Next'))
        pager.append('</nav>')
    lead = ('按题材与空间筛选；点「加入询价」多选带入清单，点画面进入单幅页，可在同一画面下换尺寸与工艺。'
            if zh else
            'Filter by subject and space. Add multiple references to your shortlist, or open any picture to specify sizes and process tiers for the same image.')
    return """
<section class="section"><div class="sec-head"><span class="num">01</span><h2>%s</h2></div>
<p class="sec-lead">%s · %d %s</p>
<div class="cat-filter" id="cat-filter">%s<span class="cat-count" id="cat-count"></span></div>
<div class="cat-grid" id="cat-grid">%s</div>
%s
</section>""" % (
        '作品与场景参考图录' if zh else 'Reference catalogue by subject & space',
        _esc(lead), total, '幅参考画面' if zh else 'references',
        ''.join(filters), ''.join(cards), ''.join(pager))


def catalog_detail_section(lang, item):
    """单幅画面页：同一画面下的规格 × 工艺组合，可直接点选带入清单。"""
    zh = lang != 'en'
    title = item['zh'] if zh else item['en']
    detail = ('/en/catalog/%s/' if not zh else '/catalog/%s/') % item['id'].lower()
    base_proc = item['process']
    rows = []
    for cm, inch in DETAIL_SIZES:
        cells = ''
        for key, zh_lbl, en_lbl in PROCESS_KEYS:
            cells += '<td>%s</td>' % _pick({
                'id': item['id'], 'zh': item['zh'], 'en': item['en'],
                'cm': cm, 'in': inch, 'process': key, 'space': item['space'],
                'img': item['img'], 'url': detail,
                'label': '%s · %s cm' % (title, cm),
            }, '＋ 加入', '＋ Add')
        rows.append('<tr><td><b>%s cm</b></td><td>%s in</td>%s</tr>' % (cm, inch, cells))
    lead = ('同一画面可按下列常用尺寸与工艺分别下单；点击即带入询价清单，幅数在清单中修改。'
            if zh else
            'The same image can be ordered in any of these sizes and process tiers. Add to your shortlist and set quantities there.')
    return """
<section class="section"><div class="sec-head"><span class="num">01</span><h2>%s</h2></div>
<p class="sec-lead">%s</p>
<div class="detail-photo"><img src="/assets/cat/%s" alt="%s"></div>
<div class="detail-facts"><span>%s</span><span>%s cm / %s in</span><span>%s</span></div>
<table><thead><tr><th>%s</th><th>%s</th><th>%s</th><th>%s</th><th>%s</th><th>%s</th></tr></thead>
<tbody>%s</tbody></table>
<p class="src">%s</p>
<a class="cta-dark" href="%s">%s →</a>
</section>""" % (
        '画面与可选规格' if zh else 'Image & configurable sizes',
        _esc(lead), item['img'], _esc(title),
        item['id'], _esc(item['cm']), _esc(item['in']),
        _esc(dict((k, z if zh else e) for k, z, e in PROCESS_KEYS)[base_proc]),
        '尺寸（cm）' if zh else 'Size (cm)', '尺寸（in）' if zh else 'Size (in)',
        '纯打印 / 微喷' if zh else 'Pure print / giclée', '印+画' if zh else 'Print + hand',
        '纯手绘' if zh else 'Hand-painted', '原创定制' if zh else 'Original',
        ''.join(rows),
        ('画面净尺寸；是否含外框、笔触等级与批次数量写进订单后确认。3D 立体打印、掐丝珐琅彩等延伸工艺见 <a href="/gongying/">工艺与规格</a>。' if zh else
         'Canvas image area; frame inclusion, brushwork grade and batch quantity are confirmed on the order. Extended processes such as 3D textured printing and cloisonné enamel are listed on <a href="/en/sourcing/">Processes &amp; Sizes</a>.'),
        '/inquiry/' if zh else '/en/inquiry/',
        '提交采购需求' if zh else 'Send your brief')


CATALOG_CSS = """
.cat-filter{display:flex;flex-wrap:wrap;align-items:center;gap:8px;margin:0 0 26px;padding:0 0 18px;border-bottom:1px solid var(--line)}
.fbtn{border:1px solid var(--line);background:var(--card);color:var(--muted);border-radius:999px;padding:6px 15px;font:600 12.5px var(--sans);cursor:pointer;transition:all .18s}
.fbtn:hover{border-color:var(--accent);color:var(--accent)}
.fbtn.on{background:var(--ink);color:#fff;border-color:var(--ink)}
.fsep{width:1px;height:20px;background:var(--line);margin:0 6px}
.cat-count{margin-left:auto;font-size:12px;color:var(--muted)}
.cat-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:18px}
.cat-card{background:var(--card);border:1px solid var(--line);border-radius:2px;overflow:hidden}
.cat-img{position:relative;aspect-ratio:4/3;overflow:hidden;background:#e7dfd2}
.cat-img img{width:100%;height:100%;object-fit:cover;transition:transform .45s ease}
.cat-card:hover img{transform:scale(1.04)}
.cat-over{position:absolute;left:0;right:0;bottom:0;padding:24px 14px 42px;background:linear-gradient(180deg,transparent,rgba(18,16,14,.86));color:#fff;display:flex;flex-wrap:wrap;gap:4px 10px;align-items:baseline}
.cat-over span{font-size:11px;letter-spacing:.1em;text-transform:uppercase;color:#e6c8b6}
.cat-over b{font-size:13px;font-weight:600}
.cat-over em{font-size:11.5px;font-style:normal;color:#cfc6b8}
.pick-btn{position:absolute;left:10px;right:10px;bottom:10px;z-index:3;border:1px solid rgba(255,255,255,.7);background:rgba(20,18,16,.72);color:#fff;border-radius:2px;padding:6px 10px;font:600 12px var(--sans);cursor:pointer;transition:all .18s;backdrop-filter:blur(3px)}
.pick-btn:hover{background:var(--accent);border-color:var(--accent)}
.pick-btn.picked{background:var(--accent);border-color:var(--accent)}
table .pick-btn{position:static;display:inline-block;white-space:nowrap;background:var(--card);color:var(--accent);border-color:var(--accent);font-size:11.5px;padding:5px 10px}
table .pick-btn:hover,table .pick-btn.picked{background:var(--accent);color:#fff}
.cat-meta{padding:12px 14px;display:flex;flex-direction:column;gap:3px}
.cat-meta .cid{font:11px Georgia,serif;letter-spacing:.1em;color:var(--accent)}
.cat-meta b{font-size:14px;font-weight:600;line-height:1.4}
.cat-meta a{text-decoration:none;color:inherit}
.cat-meta>span:last-child{font-size:12px;color:var(--muted)}
.cat-photo{display:block;text-decoration:none}
.cat-pager{display:flex;flex-wrap:wrap;gap:8px;margin-top:28px;padding-top:20px;border-top:1px solid var(--line)}
.cat-pager a{text-decoration:none;border:1px solid var(--line);background:var(--card);color:var(--muted);padding:6px 14px;border-radius:2px;font-size:13px}
.cat-pager a.on,.cat-pager a:hover{background:var(--ink);color:#fff;border-color:var(--ink)}
.detail-photo{max-width:720px;margin:0 auto 22px}
.detail-photo img{width:100%;display:block;border:1px solid var(--line)}
.detail-facts{display:flex;flex-wrap:wrap;gap:10px 24px;margin-bottom:24px;font-size:13px;color:var(--muted)}
.detail-facts span:first-child{font:600 13px Georgia,serif;color:var(--accent);letter-spacing:.08em}
.brief-thumb{width:64px;height:48px;object-fit:cover;display:block;border:1px solid var(--line)}
.brief-cell{display:flex;gap:12px;align-items:center}
.brief-cell a{text-decoration:none;color:inherit}
.brief-view{display:block;margin-top:4px;font-size:11.5px}
.brief-view a{color:var(--accent)}
@media(max-width:980px){.cat-grid{grid-template-columns:repeat(2,1fr)}}
@media(max-width:520px){.cat-grid{grid-template-columns:1fr}.cat-count{margin-left:0;width:100%}}
"""

CATALOG_JS = """
<script>
(function(){
  var box=document.getElementById('cat-filter'),grid=document.getElementById('cat-grid'),cnt=document.getElementById('cat-count');
  if(!box||!grid) return;
  var state={topic:'all',space:'all'},cards=[].slice.call(grid.querySelectorAll('.cat-card'));
  function apply(){
    var n=0;
    cards.forEach(function(c){
      var ok=(state.topic==='all'||c.dataset.topic===state.topic)&&(state.space==='all'||c.dataset.space===state.space);
      c.style.display=ok?'':'none'; if(ok) n++;
    });
    cnt.textContent=String(n)+' / '+String(cards.length);
  }
  box.addEventListener('click',function(e){
    var b=e.target.closest('.fbtn'); if(!b) return;
    var g=b.dataset.group; state[g]=b.dataset.value;
    [].slice.call(box.querySelectorAll('.fbtn[data-group="'+g+'"]')).forEach(function(x){x.classList.toggle('on',x===b)});
    apply();
  });
  apply();
})();
</script>
"""
