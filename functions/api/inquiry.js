// Cloudflare Pages Function: 同域 /api/inquiry 询价转发
// 环境变量 SERVERCHAN_SENDKEY 在 Cloudflare Pages 控制台配置（secret_text），不入库。

export async function onRequestPost({ request, env }) {
  const key = String(env.SERVERCHAN_SENDKEY || '').trim();
  if (!key) return Response.json({ ok: false, error: 'server_misconfigured' }, { status: 500 });
  let body;
  try { body = await request.json(); } catch { return Response.json({ ok: false, error: 'bad_json' }, { status: 400 }); }
  const clean = (v, n) => String(v || '').trim().slice(0, n);
  const type = clean(body.type, 120), spec = clean(body.spec, 400),
        delivery = clean(body.delivery, 200), email = clean(body.email, 160);
  if (!type || !spec || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email))
    return Response.json({ ok: false, error: 'invalid_fields' }, { status: 400 });
  const title = '[dafen.cn 询价] ' + type;
  const md = `**类型**：${type}\n\n**规格**：${spec}\n\n**交期/目的地**：${delivery || '未填'}\n\n**联系邮箱**：${email}\n`;
  const form = new URLSearchParams({ title, desp: md });
  try {
    const r = await fetch('https://sctapi.ftqq.com/' + encodeURIComponent(key) + '.send', {
      method: 'POST', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: form.toString()
    });
    const j = await r.json();
    if (j && j.code === 0) return Response.json({ ok: true });
    return Response.json({ ok: false, error: 'forward_failed' }, { status: 502 });
  } catch {
    return Response.json({ ok: false, error: 'forward_error' }, { status: 502 });
  }
}
