#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""dafen.cn 产业动态候选抓取器（纯标准库，只产候选、不自动发布）。

实测可用信源（2027-01-01）：
  - 龙岗政府在线 政务动态 /gab/zwdt/  与 街道动态 /gab/jddt/（含 index_2.html 分页）
  - 深圳市政府在线 政务动态 /cn/xxgk/zfxxgj/zwdt/
已测不可用（勿再接入）：Google News RSS 超时、Bing News RSS format=rss 已返回 HTML、
  szdafen.com TLS 握手失败、雅昌软 404、cnicif.com 前端 SPA 且 /api/ 报系统繁忙。

命中关键词的标题写入项目根目录「更新候选-YYYY-MM-DD.md」供人工/助手复核；
只有经核实、确定对采购方有信息价值的条目才追加到 site/feed.json 并重建部署。
用法：python update_feed.py [--pages 3] [--json]
"""

import argparse
import datetime
import html
import io
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(ROOT)
HOST_LG = 'https://www.lg.gov.cn'
HOST_SZ = 'https://www.sz.gov.cn'

FEEDS = [
    ('龙岗政府在线 · 政务动态', HOST_LG + '/gab/zwdt/'),
    ('龙岗政府在线 · 街道动态', HOST_LG + '/gab/jddt/'),
    ('深圳市政府在线 · 政务动态', HOST_SZ + '/cn/xxgk/zfxxgj/zwdt/'),
]
KEYWORDS = ('大芬', '油画', '双年展', '文博会', '离境退税', '外卡', '画作', '画廊')
LINK_RE = re.compile(r'<a[^>]+href="([^"]*post_\d+\.html)"[^>]*>(.*?)</a>', re.S | re.I)


def fetch(url, timeout=15):
    # Python OpenSSL 与政府站 ECDHE 协商报 BAD_ECPOINT；Windows curl(schannel) 直连实测稳定
    cmd = ['curl', '-sS', '-L', '--noproxy', '*', '-m', str(timeout),
           '-A', 'Mozilla/5.0 (compatible; dafen-feed-check/1.0)', url]
    p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=timeout + 5)
    if p.returncode != 0:
        raise RuntimeError(p.stderr.decode('utf-8', 'ignore').strip()[:120])
    raw = p.stdout
    for enc in ('utf-8', 'gb18030'):
        try:
            return raw.decode(enc)
        except UnicodeDecodeError:
            continue
    return raw.decode('utf-8', 'ignore')


def page_urls(base, pages):
    out = []
    for i in range(1, pages + 1):
        if i == 1:
            out.append(base)
        elif base.endswith('/'):
            out.append(base + 'index_%d.html' % i)
        else:
            out.append(base + '/index_%d.html' % i)
    return out


def collect(pages):
    seen = set()
    hits = []
    for label, base in FEEDS:
        for url in page_urls(base, pages):
            try:
                body = fetch(url)
            except Exception as e:
                print('[skip] %s -> %s' % (url, str(e)[:90]), file=sys.stderr)
                continue
            for m in LINK_RE.finditer(body):
                href = m.group(1)
                title = html.unescape(re.sub(r'<[^>]+>', '', m.group(2))).strip()
                title = re.sub(r'\s+', ' ', title)
                if not title or len(title) < 6:
                    continue
                if href.startswith('/'):
                    full = (HOST_LG if 'lg.gov.cn' in url else HOST_SZ) + href
                elif href.startswith('http'):
                    full = href
                else:
                    full = url.rsplit('/', 1)[0] + '/' + href
                if full in seen or not any(k in title for k in KEYWORDS):
                    continue
                seen.add(full)
                hits.append({'title': title, 'url': full, 'source': label, 'list_url': url})
    return hits


def load_known():
    fp = os.path.join(ROOT, 'feed.json')
    if not os.path.exists(fp):
        return set()
    with io.open(fp, encoding='utf-8') as f:
        return set(item['source'] + '|' + item['title_zh'] for item in json.load(f).get('items', []))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--pages', type=int, default=3)
    ap.add_argument('--json', action='store_true')
    args = ap.parse_args()
    hits = collect(args.pages)
    if args.json:
        print(json.dumps(hits, ensure_ascii=False, indent=2))
        return
    today = datetime.date.today().isoformat()
    lines = [
        '# 产业动态抓取候选 · %s' % today,
        '',
        '> 抓取器：`site/update_feed.py`；仅列候选，不自动发布。',
        '> 已核实才追加到 `site/feed.json` → `python build.py` → `python deploy.py`。',
        '',
        '## 命中 %d 条' % len(hits),
        '',
    ]
    if not hits:
        lines.append('本轮无「大芬 / 油画 / 双年展 / 退税 / 外卡 / 画廊」相关新标题。')
    for h in hits:
        lines.append('- **%s** — %s（抓取页：%s）' % (h['title'], h['source'], h['list_url']))
    lines += [
        '',
        '## 信源状态（2027-01-01 实测）',
        '',
        '- 可用：龙岗政府在线政务动态/街道动态、深圳市政府在线政务动态、南方日报（人工核对）、Google Alerts 邮件（人工核对）。',
        '- 不可用：Google News RSS（超时）、Bing News RSS `format=rss`（已改回 HTML）、`szdafen.com`（TLS 握手失败）、文博会 `cnicif.com`（SPA + `/api/` 报错）、雅昌（软 404）。',
        '',
    ]
    out = os.path.join(BASE, '更新候选-%s.md' % today)
    with io.open(out, 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(lines))
    print('wrote %s (%d hits)' % (out, len(hits)))


if __name__ == '__main__':
    main()
