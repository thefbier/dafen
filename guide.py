#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""常青采购知识模块：挂墙比例、尺寸口径、肌理识别、绷框防潮与下单防错。
不写新闻日期，供 build.py 调用。
"""


def _esc(s):
    return (str(s).replace('&', '&amp;').replace('<', '&lt;')
            .replace('>', '&gt;').replace('"', '&quot;'))


def _pick(attrs, zh, en):
    return ('<button type="button" class="pick-btn" data-brief-add '
            'data-cm="%s" data-in="%s" data-label="%s" data-process="%s" data-scene="%s">%s</button>' % (
                _esc(attrs.get('cm', '')), _esc(attrs.get('in', '')),
                _esc(attrs.get('label', '')), _esc(attrs.get('process', 'hand')),
                _esc(attrs.get('scene', '')), zh if zh else en))


def guide_section(lang):
    zh = lang != 'en'
    if zh:
        ratio_rows = [
            ('单人沙发 / 床头上方', '沙发宽度的 2/3', '40×50 / 50×70 cm', '16×20 / 20×28 in', '2:3 或 4:5', 'guestroom'),
            ('客厅主墙', '墙宽的 60%–75%', '60×90 / 80×120 cm', '24×36 / 32×48 in', '2:3 或 3:4', 'residential'),
            ('酒店客房床头', '床宽对齐或略窄', '50×70 / 60×90 cm', '20×28 / 24×36 in', '2:3', 'hotel'),
            ('走廊 / 玄关端景', '墙宽的 50%–65%', '40×60 / 60×80 cm', '16×24 / 24×32 in', '2:3 或竖幅', 'residential'),
            ('大堂 / 宴会厅主墙', '墙宽的 70% 以上', '100×150 / 120×180 cm', '40×60 / 48×72 in', '横幅或双拼', 'hotel'),
        ]
        rows = ''.join(
            '<tr><td><b>%s</b></td><td>%s</td><td>%s</td><td>%s</td><td>%s</td>'
            '<td>%s</td></tr>' % (
                _esc(a), _esc(b), _esc(c), _esc(d), _esc(e),
                _pick({'cm': c.replace(' cm', ''), 'in': d.replace(' in', ''),
                       'label': '%s · %s / %s' % (a, c, d),
                       'process': 'hand', 'scene': sc}, '＋ 加入', ''))
            for a, b, c, d, e, sc in ratio_rows)
        return """
<section class="section"><div class="sec-head"><span class="num">01</span><h2>挂画尺寸与墙面比例速查</h2></div>
<p class="sec-lead">先定墙，再定画。常用经验是画幅宽度约为墙面宽度的 60%%–75%%，或沙发宽度的三分之二；挂画中心离地约 145–150 cm，与视线齐平。点右侧可直接把该规格带入询价清单。</p>
<table><thead><tr><th>位置</th><th>宽度参照</th><th>常用公制</th><th>常用英制</th><th>常见比例</th><th>选样</th></tr></thead><tbody>%s</tbody></table>
<p class="src">以上为常见挂画比例，实际以现场墙宽、家具高度与门框视线为准；落地高背家具与挑空空间需另算。</p></section>
<section class="section"><div class="sec-head"><span class="num">02</span><h2>画面净尺寸，不等于含框尺寸</h2></div>
<div class="rows"><div class="row"><div class="row-img"><img src="/assets/craft-detail.webp" alt="厚涂油画的立体笔触与画布肌理" loading="lazy"></div>
<div><span class="eyebrow">DIMENSIONS · 01</span><h3>报单先说净尺寸</h3>
<p>常规报价按画面净尺寸（内框绷布尺寸）计算，外框宽度与材质单独列价。含框总尺寸须在订单上写明「画面 ×× cm，含框外尺寸 ×× cm」，避免到货比预留墙面大出一圈。</p>
<ul><li>绷框有内框厚度，通常 2–4 cm，挂墙深度需预留</li><li>圆形、拱形与异形按直径或外接矩形另计</li><li>同一房型多幅配画，统一按同一净尺寸与框宽下单</li></ul></div></div></div></section>
<section class="section"><div class="sec-head"><span class="num">03</span><h2>四条制作路线，侧光下看得见</h2></div>
<div class="rows">
<div class="row"><div class="row-img"><img src="/assets/craft-giclee.webp" alt="大幅面微喷在油画布上输出" loading="lazy"></div>
<div><span class="eyebrow">TEXTURE · 01</span><h3>纯打印</h3>
<p>艺术微喷、仿真油画与布面喷绘直接输出在纸面或油画布上，表面平整、无颜料厚度，可装框或绷框；同一底图复制一致性高。</p></div></div>
<div class="row reverse"><div class="row-img"><img src="/assets/craft-print-hand.webp" alt="印刷底图上叠加手绘笔触" loading="lazy"></div>
<div><span class="eyebrow">TEXTURE · 02</span><h3>印+画</h3>
<p>喷绘底图平滑均匀，局部手绘颜料浮在印刷层之上，两者交界可辨。成本低于纯手绘，订单上须写明「印+画」及手绘覆盖比例。</p></div></div>
<div class="row"><div class="row-img"><img src="/assets/craft-hand.webp" alt="纯手绘颜料的立体起伏" loading="lazy"></div>
<div><span class="eyebrow">TEXTURE · 03</span><h3>纯手绘</h3>
<p>侧光下颜料有立体起伏，笔触方向随画面结构变化。同一底图可按笔触等级分层报价，适合批量工程与零售备货。</p></div></div>
<div class="row reverse"><div class="row-img"><img src="/assets/craft-3d-print.webp" alt="立体打印形成的浮雕肌理" loading="lazy"></div>
<div><span class="eyebrow">TEXTURE · 04</span><h3>延伸工艺</h3>
<p>3D 立体打印可按原作笔触厚度 1:1 复刻肌理；掐丝珐琅彩画以金属丝掐丝点蓝封釉。两者均按版权、肌理与手工繁简单独确认。</p></div></div>
</div>
<p style="margin-top:20px"><a class="cta" href="/shibie/">买前识别：四条路线与凭证对照 →</a></p></section>
<section class="section"><div class="sec-head"><span class="num">04</span><h2>绷框、含水率与长途防潮</h2></div>
<div class="banner-img"><img src="/assets/export-crate.webp" alt="艺术品发运前的免熏蒸木箱打包" loading="lazy"></div>
<ul class="checklist">
<li>亚麻布绷框需平衡张力与含水率，潮湿地区先适应环境再上墙</li>
<li>出口用免熏蒸木箱，不用普通实木箱；画布加防潮层与无酸纸隔层</li>
<li>四角护角、逐幅编号，批量按楼层与房型分层打包</li>
<li>保价金额、破损处理与报关责任在下单前写进订单</li>
</ul>
<p><a class="cta" href="/chukou/">出口与发运：木箱、退税与确权 →</a></p></section>
<section class="section"><div class="sec-head"><span class="num">05</span><h2>厘米与英寸，下单别换错</h2></div>
<p class="sec-lead">1 in = 2.54 cm。国内工程常按 cm 报单，欧美酒店与零售常按 in 报单；两边对照时取最接近的常用画框规格，并在订单上同时标注两套数字。</p>
<table><thead><tr><th>公制（cm）</th><th>英制（in）</th><th>常见对应用途</th></tr></thead><tbody>
<tr><td><b>30×40 cm</b></td><td>12×16 in</td><td>小幅零售、样板间、连画</td></tr>
<tr><td><b>50×70 cm</b></td><td>20×28 in</td><td>酒店客房主规格</td></tr>
<tr><td><b>60×90 cm</b></td><td>24×36 in</td><td>酒店与连锁标准规格</td></tr>
<tr><td><b>80×120 cm</b></td><td>32×48 in</td><td>大堂与公共空间横幅</td></tr>
<tr><td><b>120×180 cm</b></td><td>48×72 in</td><td>大幅主画，独立木箱发运</td></tr>
</tbody></table>
<p><a class="cta" href="/gongying/">完整 cm / in 规格表与批量档位 →</a></p></section>
<section class="section"><div class="sec-head"><span class="num">06</span><h2>底图来源与书面授权</h2></div>
<p>按已有图像临摹或复制前，先明确底图来源与复制授权范围；临摹在世作者作品、品牌标识与摄影作品尤其需要书面确认。原创与定制则在订单上写明作者署名、创作日期、凭证形式与修改轮次。</p>
<a class="cta-dark" href="/inquiry/">带着规格与清单提交采购需求 →</a></section>
""" % rows
    ratio_en = [
        ('Sofa / headboard wall', '2/3 of sofa width', '40×50 / 50×70 cm', '16×20 / 20×28 in', '2:3 or 4:5', 'guestroom'),
        ('Living room feature wall', '60%–75% of wall width', '60×90 / 80×120 cm', '24×36 / 32×48 in', '2:3 or 3:4', 'residential'),
        ('Hotel guestroom headboard', 'Aligned with or narrower than bed', '50×70 / 60×90 cm', '20×28 / 24×36 in', '2:3', 'hotel'),
        ('Hallway / entryway end', '50%–65% of wall width', '40×60 / 60×80 cm', '16×24 / 24×32 in', '2:3 or vertical', 'residential'),
        ('Lobby / ballroom wall', 'Over 70% of wall width', '100×150 / 120×180 cm', '40×60 / 48×72 in', 'Wide or diptych', 'hotel'),
    ]
    rows = ''.join(
        '<tr><td><b>%s</b></td><td>%s</td><td>%s</td><td>%s</td><td>%s</td>'
        '<td>%s</td></tr>' % (
            _esc(a), _esc(b), _esc(c), _esc(d), _esc(e),
            _pick({'cm': c.replace(' cm', ''), 'in': d.replace(' in', ''),
                   'label': '%s · %s / %s' % (a, c, d),
                   'process': 'hand', 'scene': sc}, '', '＋ Add'))
        for a, b, c, d, e, sc in ratio_en)
    return """
<section class="section"><div class="sec-head"><span class="num">01</span><h2>Wall proportions &amp; hanging height</h2></div>
<p class="sec-lead">Start with the wall, then the canvas. A common guide is 60%%–75%% of wall width, or about two-thirds of the sofa below; centre the piece at roughly 145–150 cm from the floor, at eye level. Add any row directly to your brief.</p>
<table><thead><tr><th>Location</th><th>Width guide</th><th>Metric</th><th>Inches</th><th>Ratio</th><th>Pick</th></tr></thead><tbody>%s</tbody></table>
<p class="src">These are common hanging proportions; measure the actual wall, furniture height and sightlines before ordering. Double-height and high-backed furniture need separate sizing.</p></section>
<section class="section"><div class="sec-head"><span class="num">02</span><h2>Canvas size is not framed size</h2></div>
<div class="rows"><div class="row"><div class="row-img"><img src="/assets/craft-detail.webp" alt="Impasto oil paint relief and canvas texture" loading="lazy"></div>
<div><span class="eyebrow">DIMENSIONS · 01</span><h3>Specify the image area first</h3>
<p>Quotes are normally based on canvas image area (stretched inner frame). Frame width and material are priced separately. Write both on the order: "image ×× cm, outer framed size ×× cm" so the piece fits the reserved wall space.</p>
<ul><li>Stretcher bars add roughly 2–4 cm of depth to allow for on the wall</li><li>Round, arched and custom shapes are quoted by diameter or bounding rectangle</li><li>For repeat room sets, hold one image size and one frame width across the batch</li></ul></div></div></div></section>
<section class="section"><div class="sec-head"><span class="num">03</span><h2>Four production routes, visible under raking light</h2></div>
<div class="rows">
<div class="row"><div class="row-img"><img src="/assets/craft-giclee.webp" alt="Large-format giclée printing on canvas" loading="lazy"></div>
<div><span class="eyebrow">TEXTURE · 01</span><h3>Pure print</h3>
<p>Giclée and canvas prints are output directly onto art paper or canvas, then framed or stretched. The surface is flat with no paint relief and stays consistent across repeat runs.</p></div></div>
<div class="row reverse"><div class="row-img"><img src="/assets/craft-print-hand.webp" alt="Hand-painted strokes applied over a printed ground" loading="lazy"></div>
<div><span class="eyebrow">TEXTURE · 02</span><h3>Print + hand</h3>
<p>A smooth printed ground with local hand-applied strokes sitting above it. Lower cost than fully hand-painted work — state "print + hand" and the extent of hand coverage on the order.</p></div></div>
<div class="row"><div class="row-img"><img src="/assets/craft-hand.webp" alt="Raised hand-painted oil strokes" loading="lazy"></div>
<div><span class="eyebrow">TEXTURE · 03</span><h3>Fully hand-painted</h3>
<p>Real paint relief under side light, with stroke direction following the composition. The same source image can be quoted by brushwork grade for hotel batches or retail stock.</p></div></div>
<div class="row reverse"><div class="row-img"><img src="/assets/craft-3d-print.webp" alt="3D printed relief texture" loading="lazy"></div>
<div><span class="eyebrow">TEXTURE · 04</span><h3>Extended processes</h3>
<p>3D textured printing reproduces brush relief 1:1 from a licensed original; cloisonné enamel painting uses metal wire outlines filled with enamel and sand. Both are quoted by licensing, texture and craft complexity.</p></div></div>
</div>
<p style="margin-top:20px"><a class="cta" href="/en/sourcing/">Compare all four routes →</a></p></section>
<section class="section"><div class="sec-head"><span class="num">04</span><h2>Stretching, humidity and long-haul packing</h2></div>
<div class="banner-img"><img src="/assets/export-crate.webp" alt="Fumigation-free wooden crate for art shipments" loading="lazy"></div>
<ul class="checklist">
<li>Balance canvas tension and moisture content; let stretched work acclimatise before hanging</li>
<li>Use fumigation-free wooden crates for export, never raw timber</li>
<li>Moisture barrier, acid-free interleave, corner guards and piece-by-piece numbering</li>
<li>Agree insured value, damage terms and customs responsibility before dispatch</li>
</ul>
<p><a class="cta" href="/en/export/">Shipping &amp; Export: crating, refunds and rights →</a></p></section>
<section class="section"><div class="sec-head"><span class="num">05</span><h2>Keeping centimetres and inches straight</h2></div>
<p class="sec-lead">1 in = 2.54 cm. Domestic projects often specify centimetres while North American and European hotels order in inches. Put both figures on the order so teams on either side read the same size.</p>
<table><thead><tr><th>Metric (cm)</th><th>Inches (in)</th><th>Typical application</th></tr></thead><tbody>
<tr><td><b>30×40 cm</b></td><td>12×16 in</td><td>Small retail / showroom / diptych</td></tr>
<tr><td><b>50×70 cm</b></td><td>20×28 in</td><td>Hotel guestroom standard</td></tr>
<tr><td><b>60×90 cm</b></td><td>24×36 in</td><td>Hotel &amp; chain standard</td></tr>
<tr><td><b>80×120 cm</b></td><td>32×48 in</td><td>Lobby / wide wall</td></tr>
<tr><td><b>120×180 cm</b></td><td>48×72 in</td><td>Statement piece, single crate</td></tr>
</tbody></table>
<p><a class="cta" href="/en/sourcing/">Full inch &amp; metric tables and quantity bands →</a></p></section>
<section class="section"><div class="sec-head"><span class="num">06</span><h2>Source images &amp; written rights</h2></div>
<p>Before reproducing an existing image, confirm where it came from and the scope of reproduction rights — especially for works by living artists, brand marks and photography. For originals and commissions, put the artist name, creation date, provenance document and revision rounds on the order.</p>
<a class="cta-dark" href="/en/inquiry/">Send your specification &amp; shortlist →</a></section>
""" % rows
