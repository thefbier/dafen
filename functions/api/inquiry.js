// Cloudflare Pages Function: 同域 /api/inquiry 询价通知
// 通道优先级：Cloudflare Send Email 绑定 NOTIFY_EMAIL（免费、无日限，发往已验证目标邮箱）
//             → Server酱 SERVERCHAN_SENDKEY（免费版仅 5 条/天，仅作兜底）
// 两个凭据都只在 Cloudflare Pages 控制台配置，绝不入库。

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
  const spec = text(body.spec, 400);
  const delivery = text(body.delivery, 200);
  const email = text(body.email, 160);
  if (!type || !spec || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) {
    return Response.json({ ok: false, error: 'invalid_fields' }, { status: 400 });
  }

  const title = '[大芬油画网询价] ' + type;
  const lines = [
    '项目类型：' + type,
    '尺寸、数量与工艺：' + spec,
    '交期与目的地：' + (delivery || '未填'),
    '联系邮箱：' + email,
    '来源页：' + text(request.headers.get('referer'), 200),
  ];

  // 1) 首选：Cloudflare 原生发信（Workers Free 发往已验证目标地址免费且无日限）
  if (env.NOTIFY_EMAIL && typeof env.NOTIFY_EMAIL.send === 'function') {
    try {
      const from = text(env.MAIL_FROM, 160) || 'noreply@dafen.cn';
      const raw = 'From: ' + from + '\nSubject: ' + title + '\n\n' + lines.join('\n') + '\n';
      await env.NOTIFY_EMAIL.send(new EmailMessage(raw));
      return Response.json({ ok: true, channel: 'email' });
    } catch {
      // 发信域未接入或目标地址未验证时，落到 Server酱兜底
    }
  }

  // 2) 兜底：Server酱（免费 5 条/天，用完即拒收）
  const key = text(env.SERVERCHAN_SENDKEY, 200);
  if (!key) {
    return Response.json({ ok: false, error: 'notify_not_configured' }, { status: 500 });
  }
  try {
    const form = new URLSearchParams({
      title,
      desp: lines.slice(0, 4).join('\n\n'),
    });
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
