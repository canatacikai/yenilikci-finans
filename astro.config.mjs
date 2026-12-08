import { defineConfig } from 'astro/config';
import sitemap from '@astrojs/sitemap';

// Primary domain: yenilikcifinans.org (yenilikcifinans.com redirects here).
export default defineConfig({
  site: process.env.SITE ?? 'https://yenilikcifinans.org',
  base: process.env.BASE ?? '/',
  integrations: [sitemap()],
  markdown: { shikiConfig: { theme: 'github-light' } },
});
