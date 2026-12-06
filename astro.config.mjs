import { defineConfig } from 'astro/config';
import sitemap from '@astrojs/sitemap';

// Update `site` once the domain is final.
export default defineConfig({
  site: 'https://yenilikcifinans.com',
  integrations: [sitemap()],
  markdown: { shikiConfig: { theme: 'github-light' } },
});
