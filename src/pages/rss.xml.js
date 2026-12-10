import rss from '@astrojs/rss';
import { getCollection } from 'astro:content';

export async function GET(context) {
  const posts = (await getCollection('yazilar', ({ data }) => !data.taslak))
    .sort((a, b) => b.data.tarih.valueOf() - a.data.tarih.valueOf());
  return rss({
    title: 'Yenilikçi Finans',
    description: 'Etki yatırımı ve yenilikçi finans üzerine notlar ve güncellemeler.',
    site: context.site,
    items: posts.map((p) => ({
      title: p.data.baslik,
      description: p.data.ozet,
      pubDate: p.data.tarih,
      link: `${import.meta.env.BASE_URL.replace(/\/$/, '')}/yazilar/${p.id}/`,
    })),
    customData: '<language>tr-tr</language>',
  });
}
