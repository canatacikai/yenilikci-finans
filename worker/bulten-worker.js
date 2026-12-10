// Cloudflare Worker: bülten formundan gelen üyelikleri Notion veri tabanına yazar.
// Gerekli ayarlar (Workers > Settings > Variables):
//   NOTION_TOKEN  (Secret)  Notion entegrasyonunun gizli anahtarı
//   NOTION_DB     (Text)    43274f8bf8f681f384ced950d8cf26e0
//   ALLOWED_ORIGIN (Text)   https://yenilikcifinans.org
const json = (obj, status, origin) =>
  new Response(JSON.stringify(obj), {
    status,
    headers: {
      'content-type': 'application/json',
      'access-control-allow-origin': origin,
      'access-control-allow-methods': 'POST, OPTIONS',
      'access-control-allow-headers': 'content-type',
    },
  });

export default {
  async fetch(req, env) {
    const origin = env.ALLOWED_ORIGIN || 'https://yenilikcifinans.org';
    if (req.method === 'OPTIONS') return json({}, 204, origin);
    if (req.method !== 'POST') return json({ error: 'method' }, 405, origin);
    if (req.headers.get('origin') !== origin) return json({ error: 'origin' }, 403, origin);

    const f = await req.formData();
    if (f.get('website')) return json({ ok: true }, 200, origin); // bot tuzağı
    const email = String(f.get('email') || '').trim().toLowerCase();
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email) || email.length > 254) return json({ error: 'email' }, 400, origin);
    if (f.get('aydinlatma_okundu') !== 'evet' || f.get('acik_riza') !== 'evet') return json({ error: 'consent' }, 400, origin);

    const h = { authorization: `Bearer ${env.NOTION_TOKEN}`, 'notion-version': '2022-06-28', 'content-type': 'application/json' };

    // Aynı e-posta zaten aktifse tekrar yazma.
    const q = await fetch(`https://api.notion.com/v1/databases/${env.NOTION_DB}/query`, {
      method: 'POST', headers: h,
      body: JSON.stringify({ filter: { and: [{ property: 'E-posta', title: { equals: email } }, { property: 'Durum', select: { equals: 'Aktif' } }] }, page_size: 1 }),
    });
    if (q.ok && (await q.json()).results.length) return json({ ok: true }, 200, origin);

    const r = await fetch('https://api.notion.com/v1/pages', {
      method: 'POST', headers: h,
      body: JSON.stringify({
        parent: { database_id: env.NOTION_DB },
        properties: {
          'E-posta': { title: [{ text: { content: email } }] },
          'Durum': { select: { name: 'Aktif' } },
          'Aydınlatma Metni okundu': { checkbox: true },
          'Açık rıza verildi': { checkbox: true },
          'Onay zamanı': { date: { start: new Date().toISOString() } },
          'Metin sürümü': { rich_text: [{ text: { content: String(f.get('onay_surumu') || '').slice(0, 50) } }] },
          ...(String(f.get('kaynak') || '').startsWith(origin) ? { 'Kaynak sayfa': { url: String(f.get('kaynak')) } } : {}),
        },
      }),
    });
    return r.ok ? json({ ok: true }, 200, origin) : json({ error: 'store' }, 502, origin);
  },
};
