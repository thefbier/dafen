// Cloudflare Pages Function: 同域 /api/inquiry 询价通知
// 通道优先级：Cloudflare Email Sending REST API（免费、无日限，发往账户内已验证目标地址）
//             → Server酱 SERVERCHAN_SENDKEY（免费版仅 5 条/天，仅作兜底）
// CF_EMAIL_TOKEN 是仅含「电子邮件发送、帐户、编辑」权限的 Cloudflare API Token，
// 只存 Cloudflare Pages 加密 Secret，绝不入库。

// 生产环境注入 CF_EMAIL_TOKEN（加密 Secret）后，邮件通道为首选
const CF_ACCOUNT_ID = '3989810367253b6d5373b6e80c21f0d8';
const NOTIFY_TO = 'art@dafen.cn';
const NOTIFY_FALLBACK = 'oilpaintings@qq.com';

function text(v, n) {
  return String(v || '').trim().slice(0, n);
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
    return {
      id: text(x && x.id, 30), title: text(x && x.title, 120),
      cm: text(x && x.cm, 30), in: text(x && x.in, 30),
      process: text(x && x.process, 40), qty: Math.max(1, Math.min(9999, parseInt(x && x.qty, 10) || 1)),
    };
  }) : [];
  if (!type || (!spec && !items.length) || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) {
    return Response.json({ ok: false, error: 'invalid_fields' }, { status: 400 });
  }

  const subject = '[大芬油画网询价] ' + type;
  const lines = [
    '项目类型：' + type,
    '尺寸、数量与工艺：' + (spec || '见下方选样清单'),
    '交期与目的地：' + (delivery || '未填'),
    '联系邮箱：' + email,
    '来源页：' + text(request.headers.get('referer'), 200),
  ];
  if (items.length) {
    lines.push('选样清单：\n' + items.map(function (x, i) {
      const size = [x.cm ? x.cm + ' cm' : '', x.in ? x.in + ' in' : ''].filter(Boolean).join(' / ');
      return (i + 1) + '. ' + [x.id, x.title, size, x.process, x.qty + ' 幅'].filter(Boolean).join(' | ');
    }).join('\n'));
  }

  // 1) 首选：Cloudflare Email Sending（Workers Free 向已验证目标地址发信免费、无日限）
  const token = text(env.CF_EMAIL_TOKEN, 300);
  if (token) {
    try {
      // Cloudflare REST API 的 from 字段要求纯 ASCII（RFC 5322），中文显示名会报 10001
      const from = text(env.MAIL_FROM, 160) || 'Dafen Oil Painting <noreply@cob-led-odm.com>';
      const payload = { from, reply_to: email, subject, text: lines.join('\n\n') };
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
        if (r.ok) return Response.json({ ok: true, channel: 'email', to });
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
