# Bülten üyeliklerini Notion'a yazan Worker

1. Notion > Ayarlar > Bağlantılar > Entegrasyon geliştir: yeni bir iç entegrasyon oluşturun ("Yenilikçi Finans Bülten"), gizli anahtarı kopyalayın.
2. "Yenilikçi Finans Bülten Aboneleri" veri tabanında ... > Bağlantılar bölümünden bu entegrasyonu ekleyin.
3. Cloudflare > Workers & Pages > Create Worker. `bulten-worker.js` içeriğini yapıştırın ve yayımlayın.
4. Worker ayarlarında şu değişkenleri ekleyin: `NOTION_TOKEN` (Secret), `NOTION_DB` = `43274f8bf8f681f384ced950d8cf26e0`, `ALLOWED_ORIGIN` = `https://yenilikcifinans.org`.
5. Worker adresini GitHub'da Settings > Secrets and variables > Actions > Variables bölümüne `PUBLIC_BULTEN_ENDPOINT` olarak ekleyin ve siteyi yeniden yayımlayın.
