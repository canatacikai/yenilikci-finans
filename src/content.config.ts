import { defineCollection, z } from 'astro:content';
import { glob } from 'astro/loaders';

const yazilar = defineCollection({
  loader: glob({ pattern: '**/*.{md,mdx}', base: './src/content/yazilar' }),
  schema: z.object({
    baslik: z.string(),
    ozet: z.string(),
    tarih: z.coerce.date(),
    etiketler: z.array(z.string()).default([]),
    kategori: z.array(z.string()).optional(),
    kapak: z.string().optional(),
    kapakAciklama: z.string().optional(),
    kapakKaynak: z.string().optional(),
    kapakBaglanti: z.union([z.string().url(), z.literal("")]).optional(),
    kapakOdak: z.string().optional(),
    taslak: z.boolean().default(false),
  }),
});

export const collections = { yazilar };
