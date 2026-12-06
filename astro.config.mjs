import { defineConfig } from 'astro/config';
import sitemap from '@astrojs/sitemap';

// Update `site` once the domain is final.
export default defineConfig({
  site: process.env.SITE ?? 'https://yenilikcifinans.com',
  base: process.env.BASE ?? '/',
  integrations: [sitemap()],
  markdown: { shikiConfig: { theme: 'github-light' } },
});
