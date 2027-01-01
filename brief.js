// 选样清单：图录 / 规格表 / 场景卡统一汇入，询价页首屏自动汇总
(function () {
  var KEY = 'dafen_brief_v1';
  var en = document.documentElement.lang === 'en';
  var inquiryPath = en ? '/en/inquiry/' : '/inquiry/';
  var cataloguePath = en ? '/en/catalog/' : '/catalog/';

  function load() {
    try {
      var a = JSON.parse(localStorage.getItem(KEY) || '[]');
      return Array.isArray(a) ? a : [];
    } catch (e) { return []; }
  }
  function save(a) {
    try { localStorage.setItem(KEY, JSON.stringify(a)); } catch (e) {}
  }
  function keyOf(x) {
    return x.id || (x.cm + '|' + x.in + '|' + x.label + '|' + x.scene);
  }
  function processLabel(p) {
    var map = en
      ? { print: 'Pure print / giclée', print_hand: 'Print + hand', hand: 'Hand-painted',
          original: 'Original', relief_3d: '3D textured print', enamel: 'Cloisonné enamel' }
      : { print: '纯打印 / 微喷', print_hand: '印+画', hand: '纯手绘',
          original: '原创', relief_3d: '3D 立体打印', enamel: '掐丝珐琅彩' };
    return map[p] || '';
  }
  function titleOf(x) {
    return (en ? (x.en || x.label || x.zh) : (x.zh || x.label || x.en)) || '';
  }
  function toast(msg) {
    var el = document.getElementById('brief-toast');
    if (!el) {
      el = document.createElement('div');
      el.id = 'brief-toast';
      el.className = 'brief-toast';
      document.body.appendChild(el);
    }
    el.textContent = msg;
    el.classList.add('on');
    clearTimeout(el._t);
    el._t = setTimeout(function () { el.classList.remove('on'); }, 2200);
  }
  function syncButtons() {
    var a = load(), keys = {};
    a.forEach(function (x) { keys[keyOf(x)] = true; });
    [].slice.call(document.querySelectorAll('[data-brief-add]')).forEach(function (b) {
      var k = b.dataset.id || ((b.dataset.cm || '') + '|' + (b.dataset.in || '') + '|' + (b.dataset.label || '') + '|' + (b.dataset.scene || ''));
      var picked = !!keys[k];
      b.classList.toggle('picked', picked);
      if (b.dataset.pickText) {
        b.textContent = picked ? (en ? '✓ Added' : '✓ 已加入') : b.dataset.pickText;
      }
    });
  }
  function renderBadge() {
    var n = load().length;
    [].slice.call(document.querySelectorAll('#brief-badge b')).forEach(function (b) { b.textContent = String(n); });
    var badge = document.getElementById('brief-badge');
    if (badge) badge.classList.toggle('has-items', n > 0);
  }
  function renderList() {
    var box = document.getElementById('brief-list');
    if (!box) return;
    var a = load();
    if (!a.length) {
      box.innerHTML = '<div class="brief-empty">' +
        (en ? 'No references selected yet. ' : '尚未选入参考图录或规格。') +
        '<a href="' + cataloguePath + '">' + (en ? 'Browse the catalogue →' : '去作品图录点选 →') + '</a></div>';
    } else {
      var head = '<div class="brief-head"><b>' + (en ? 'Selected references' : '已选参考与规格') +
        '</b><span>' + (en ? a.length + ' item(s) · edit quantity below' : '共 ' + a.length + ' 项 · 可改幅数与删除') + '</span></div>' +
        '<table class="brief-table"><thead><tr><th>' + (en ? 'Picture / specification' : '画面 / 规格') +
        '</th><th>' + (en ? 'Size' : '尺寸') + '</th><th>' + (en ? 'Process' : '工艺') +
        '</th><th>' + (en ? 'Qty' : '幅数') + '</th><th></th></tr></thead><tbody>';
      var body = a.map(function (x, i) {
        var k = keyOf(x);
        var sizes = [x.cm ? x.cm + ' cm' : '', x.in ? x.in + ' in' : ''].filter(Boolean).join(' / ');
        var thumb = x.img
          ? '<a href="' + (x.url || cataloguePath) + '" target="_blank" rel="noopener"><img class="brief-thumb" src="/assets/cat/' + encodeURIComponent(x.img) + '" alt="' + titleOf(x).replace(/"/g, '&quot;') + '"></a>'
          : '';
        var name = x.id ? '<span class="cid">' + x.id + '</span> ' : '';
        if (x.url && x.id) name = '<a href="' + x.url + '" target="_blank" rel="noopener">' + x.id + '</a> ';
        return '<tr data-key="' + k.replace(/"/g, '&quot;') + '">' +
          '<td><div class="brief-cell">' + thumb + '<div><b>' + name + titleOf(x) + '</b>' +
          (x.img ? '<span class="brief-view"><a href="' + (x.url || cataloguePath) + '" target="_blank" rel="noopener">' + (en ? 'View picture →' : '看画面 →') + '</a></span>' : '') +
          '</div></div></td>' +
          '<td>' + (sizes || '—') + '</td>' +
          '<td>' + processLabel(x.process) + '</td>' +
          '<td><input type="number" min="1" max="9999" class="qty" data-idx="' + i + '" value="' + (x.qty || 1) + '"></td>' +
          '<td><button type="button" class="del" data-idx="' + i + '" aria-label="' + (en ? 'Remove' : '删除') + '">×</button></td></tr>';
      }).join('');
      box.innerHTML = head + body + '</tbody></table>' +
        '<p class="brief-more"><a href="' + cataloguePath + '">' + (en ? '＋ Add more from catalogue' : '＋ 继续从图录点选') + '</a>' +
        ' · <a href="' + (en ? '/en/sourcing/' : '/gongying/') + '">' + (en ? 'Add by size table' : '按规格表加入') + '</a>' +
        ' · <button type="button" class="clear" id="brief-clear">' + (en ? 'Clear list' : '清空清单') + '</button></p>';
    }
    var specWrap = document.getElementById('f-spec-wrap');
    if (specWrap) specWrap.style.display = a.length ? 'none' : '';
    var spec = document.getElementById('f-spec');
    if (spec) spec.required = !a.length;
  }
  function render() { renderBadge(); syncButtons(); renderList(); }

  function add(raw) {
    var item = {
      id: raw.id || '', zh: raw.zh || raw.label || '', en: raw.en || raw.label || '',
      cm: raw.cm || '', in: raw.in || '', label: raw.label || raw.zh || raw.en || '',
      process: raw.process || 'hand', scene: raw.scene || '',
      img: /^[A-Za-z0-9._-]+\.webp$/.test(raw.img || '') ? raw.img : '',
      url: raw.url || '', qty: 1
    };
    var k = keyOf(item), a = load(), found = false;
    for (var i = 0; i < a.length; i++) {
      if (keyOf(a[i]) === k) { a[i].qty = Math.min(9999, Number(a[i].qty || 1) + 1); found = true; break; }
    }
    if (!found) a.push(item);
    save(a); render();
    toast(en ? 'Added to your shortlist' : '已加入询价清单');
  }

  document.addEventListener('click', function (e) {
    var b = e.target.closest('[data-brief-add]');
    if (b) {
      e.preventDefault();
      add({
        id: b.dataset.id || '', zh: b.dataset.zh || '', en: b.dataset.en || '',
        cm: b.dataset.cm || '', in: b.dataset.in || '', label: b.dataset.label || '',
        process: b.dataset.process || 'hand', scene: b.dataset.scene || '',
        img: b.dataset.img || '', url: b.dataset.url || ''
      });
      return;
    }
    var d = e.target.closest('#brief-list .del');
    if (d) {
      var a = load(); a.splice(Number(d.dataset.idx), 1); save(a); render(); return;
    }
    if (e.target.closest('#brief-clear')) {
      save([]); render(); return;
    }
  });
  document.addEventListener('change', function (e) {
    if (e.target.matches('#brief-list .qty')) {
      var a = load(), idx = Number(e.target.dataset.idx);
      if (a[idx]) {
        a[idx].qty = Math.max(1, Math.min(9999, parseInt(e.target.value, 10) || 1));
        e.target.value = a[idx].qty; save(a);
      }
    }
  });

  var form = document.getElementById('inquiry-form');
  if (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var msg = document.getElementById('form-msg');
      var data = {};
      new FormData(form).forEach(function (v, k) { data[k] = v; });
      var a = load();
      data.items = a.map(function (x) {
        return { id: x.id, title: titleOf(x), cm: x.cm, in: x.in,
                 process: processLabel(x.process), qty: Number(x.qty || 1),
                 img: x.img || '', url: x.url || '' };
      });
      if (a.length) {
        data.spec = a.map(function (x) {
          var sizes = [x.cm ? x.cm + ' cm' : '', x.in ? x.in + ' in' : ''].filter(Boolean).join(' / ');
          return [x.id, titleOf(x), sizes, processLabel(x.process), (x.qty || 1) + (en ? ' pcs' : ' 幅')]
            .filter(Boolean).join(' | ');
        }).join('\n');
      }
      msg.className = ''; msg.textContent = en ? 'Sending…' : '正在发送…';
      fetch('/api/inquiry', {
        method: 'POST', headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(data)
      }).then(function (r) { return r.json().then(function (j) { return { ok: r.ok, j: j }; }); })
        .then(function (x) {
          if (x.ok && x.j.ok) {
            msg.className = 'ok'; msg.textContent = en ? 'Brief received.' : '需求已收到。';
            if (a.length) { save([]); render(); }
          } else {
            msg.className = 'err'; msg.textContent = en ? 'Could not send. Please retry.' : '发送未成功，请重试。';
          }
        }).catch(function () {
          msg.className = 'err'; msg.textContent = en ? 'Could not send. Please retry.' : '发送未成功，请重试。';
        });
    });
  }

  var q = (location.search.match(/[?&](?:space|scene)=([^&]+)/) || [])[1];
  if (q && document.getElementById('cat-filter')) {
    var btn = document.querySelector('#cat-filter .fbtn[data-group="space"][data-value="' + q.replace(/"/g, '') + '"]');
    if (btn) btn.click();
  }
  render();
})();
