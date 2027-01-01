// Cloudflare Pages Function: 同域 /api/inquiry 询价通知
// 通道优先级：Cloudflare Email Sending REST API（免费、无日限）
//             → Server酱 SERVERCHAN_SENDKEY（免费版仅 5 条/天，仅作兜底）
// CF_EMAIL_TOKEN 仅存 Cloudflare Pages 加密 Secret，绝不入库。

const CF_ACCOUNT_ID = '3989810367253b6d5373b6e80c21f0d8';
const NOTIFY_TO = 'art@dafen.cn';
const NOTIFY_FALLBACK = 'oilpaintings@qq.com';
const HOST = 'https://dafen.cn';

function text(v, n) {
  return String(v || '').trim().slice(0, n);
}
function esc(v) {
  return String(v || '').replace(/&/g, '&amp;').replace(/</g, '&lt;')
    .replace(/>/g, '&gt;').replace(/"/g, '&quot;');
}

export async function onRequestPost({ request, env }) {
  let body;
  try {
    body = await request.json();
  } catch {
    return Response.json({ ok: false, error: 'bad_json' }, { status: 400 });
  }
  const type = text(body.type, 120);
  const spec = text(body.spec, 1600);
  const delivery = text(body.delivery, 200);
  const email = text(body.email, 160);
  const items = Array.isArray(body.items) ? body.items.slice(0, 40).map(function (x) {
    const img = text(x && x.img, 60);
    return {
      id: text(x && x.id, 30), title: text(x && x.title, 120),
      cm: text(x && x.cm, 30), in: text(x && x.in, 30),
      process: text(x && x.process, 40), qty: Math.max(1, Math.min(9999, parseInt(x && x.qty, 10) || 1)),
      img: /^[A-Za-z0-9._-]+\.webp$/.test(img) ? img : '',
      url: text(x && x.url, 160).startsWith(HOST + '/catalog/') ? text(x && x.url, 160) : '',
    };
  }) : [];
  if (!type || (!spec && !items.length) || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) {
    return Response.json({ ok: false, error: 'invalid_fields' }, { status: 400 });
  }

  const subject = '[大芬油画网询价] ' + type;
  const lines = [
    '项目类型：' + type,
    '尺寸、数量与工艺：' + (items.length ? '共 ' + items.length + ' 项，见下方选样清单' : (spec || '未填')),
    '交期与目的地：' + (delivery || '未填'),
    '联系邮箱：' + email,
    '来源页：' + text(request.headers.get('referer'), 200),
  ];
  if (items.length) {
    lines.push('选样清单：\n' + items.map(function (x, i) {
      const size = [x.cm ? x.cm + ' cm' : '', x.in ? x.in + ' in' : ''].filter(Boolean).join(' / ');
      return (i + 1) + '. ' + [x.id, x.title, size, x.process, x.qty + ' 幅',
        x.img ? HOST + '/assets/cat/' + x.img : '', x.url].filter(Boolean).join(' | ');
    }).join('\n'));
  }

  // HTML 版本：把选样画面以 CID 内嵌，收件人一眼看到对应的是哪张画，不必靠编号猜
  const inline = [];
  const htmlRows = items.map(function (x, i) {
    const size = [x.cm ? x.cm + ' cm' : '', x.in ? x.in + ' in' : ''].filter(Boolean).join(' / ');
    let thumb = '';
    if (x.img && inline.length < 8) {
      const cid = 'brief' + i;
      inline.push({ cid, img: x.img });
      thumb = '<img src="cid:' + cid + '" width="140" style="display:block;border:1px solid #ddd">';
    } else if (x.img) {
      thumb = '<img src="' + HOST + '/assets/cat/' + esc(x.img) + '" width="140" style="display:block;border:1px solid #ddd">';
    }
    const link = x.url
      ? '<a href="' + esc(x.url) + '" style="color:#a84b2f">查看画面 →</a>'
      : '';
    return '<tr><td style="padding:10px 8px;vertical-align:top">' + thumb + '</td>'
      + '<td style="padding:10px 8px;vertical-align:top"><b>' + esc([x.id, x.title].filter(Boolean).join(' · ')) + '</b><br>'
      + esc([size, x.process, x.qty + ' 幅'].filter(Boolean).join(' · ')) + '<br>' + link + '</td></tr>';
  }).join('');
  const html = '<div style="font:14px/1.7 Arial,\'Microsoft YaHei\',sans-serif;color:#161412;max-width:640px">'
    + '<h2 style="font-size:18px;margin:0 0 14px">大芬油画网询价 · ' + esc(type) + '</h2>'
    + '<p>尺寸、数量与工艺：' + esc(items.length ? '共 ' + items.length + ' 项，见下方画面清单' : (spec || '未填')) + '</p>'
    + '<p>交期与目的地：' + esc(delivery || '未填') + '<br>联系邮箱：' + esc(email) + '</p>'
    + (items.length
      ? '<h3 style="font-size:15px;margin:18px 0 8px">选样清单（含画面）</h3>'
        + '<table style="border-collapse:collapse;width:100%">' + htmlRows + '</table>'
      : '<p>补充说明：' + esc(spec) + '</p>')
    + '<p style="color:#888;font-size:12px;margin-top:18px">' + esc(text(request.headers.get('referer'), 200)) + '</p>'
    + '</div>';

  // 1) 首选：Cloudflare Email Sending
  const token = text(env.CF_EMAIL_TOKEN, 300);
  if (token) {
    try {
      // from 字段要求纯 ASCII（RFC 5322），中文显示名会报 10001
      const from = text(env.MAIL_FROM, 160) || 'Dafen Oil Painting <noreply@cob-led-odm.com>';
      const attachments = [];
      for (const it of inline) {
        const r = await fetch(HOST + '/assets/cat/' + it.img);
        if (!r.ok) continue;
        const b64 = btoa(String.fromCharCode(...new Uint8Array(await r.arrayBuffer())));
        attachments.push({
          content: b64, disposition: 'inline', content_id: it.cid,
          filename: it.img, type: 'image/webp',
        });
      }
      const payload = { from, reply_to: email, subject, text: lines.join('\n\n'), html, attachments };
      for (const to of [NOTIFY_TO, NOTIFY_FALLBACK]) {
        const r = await fetch(
          'https://api.cloudflare.com/client/v4/accounts/' + CF_ACCOUNT_ID + '/email/sending/send',
          {
            method: 'POST',
            headers: {
              Authorization: 'Bearer ' + token,
              'Content-Type': 'application/json',
            },
            body: JSON.stringify({ ...payload, to }),
          }
        );
        if (r.ok) return Response.json({ ok: true, channel: 'email', to, thumbnails: attachments.length });
      }
    } catch {
      // 令牌失效或发信域未就绪时落到 Server酱兜底
    }
  }

  // 2) 兜底：Server酱（免费 5 条/天，用完即拒收）
  const key = text(env.SERVERCHAN_SENDKEY, 200);
  if (!key) {
    return Response.json({ ok: false, error: 'notify_not_configured' }, { status: 500 });
  }
  try {
    const form = new URLSearchParams({ title: subject, desp: lines.slice(0, 4).join('\n\n') });
    const r = await fetch('https://sctapi.ftqq.com/' + encodeURIComponent(key) + '.send', {
      method: 'POST',
      headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
      body: form.toString(),
    });
    const j = await r.json();
    if (j && j.code === 0) return Response.json({ ok: true, channel: 'serverchan' });
    return Response.json({ ok: false, error: 'forward_failed' }, { status: 502 });
  } catch {
    return Response.json({ ok: false, error: 'forward_error' }, { status: 502 });
  }
}
