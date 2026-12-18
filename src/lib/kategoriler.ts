import { slug } from './util';

export type Kategori = { ad: string; aciklama: string; etiketler: string[] };

// Kategoriler yazıların etiketlerinden türetilir. Bir yazı, etiketi eşleşen her kategoride görünür.
// Bir yazı ön bilgisinde `kategori: ["..."]` alanı varsa o alan etiketlerin yerine geçer.
export const kategoriler: Kategori[] = [
  { ad: 'Temel kavramlar', aciklama: 'Yenilikçi finansmanın temel fikirleri', etiketler: ['Yenilikçi finansman'] },
  { ad: 'Finansman araçları', aciklama: 'Gelir bağlantılı finansman, geri alınabilir hisse, sonuç odaklı sözleşme ve benzerleri', etiketler: ['Gelir bağlantılı finansman', 'Geri alınabilir hisse', 'Mezzanine', 'Geri bağışlanabilir kredi', 'Girişim sermayesi', 'Sonuç odaklı sözleşme'] },
  { ad: 'Etki ve sürdürülebilirlik', aciklama: 'Etki yatırımı, ÇSY ve iklim', etiketler: ['ÇSY', 'Etki yatırımı', 'İklim girişimleri', 'Etki işletmeleri'] },
  { ad: 'Türkiye ve yeni pazarlar', aciklama: 'Türkiye koşulları ve yeni kaynaklar', etiketler: ['Türkiye', 'İslami finans', 'Zekât', 'Teminatsız işletmeler'] },
];
export const digerKategori = 'Diğer yazılar';

export function kategorilerOf(post: any): string[] {
  const explicit: string[] | undefined = post.data.kategori;
  if (explicit?.length) return explicit;
  const tags = (post.data.etiketler as string[]).map((t) => slug(t));
  const hit = kategoriler.filter((k) => k.etiketler.some((e) => tags.includes(slug(e)))).map((k) => k.ad);
  return hit.length ? hit : [digerKategori];
}
