// Bülten üyelik formu ayarları.
// PUBLIC_BULTEN_ENDPOINT tanımlıysa form bu adrese POST eder (ör. Buttondown, Brevo, Formspree).
// Tanımlı değilse form, onay metinleriyle birlikte hazır bir e-posta taslağı açar.
export const BULTEN_ENDPOINT: string = import.meta.env.PUBLIC_BULTEN_ENDPOINT || 'https://yenilikci-bulten.can-c12.workers.dev';
export const BULTEN_EPOSTA = 'impact@alethina.com';
export const ONAY_SURUMU = 'v1-2026-12-10';
export const VERI_SORUMLUSU = 'Alethina Etki Girişimleri Danışmanlık A.Ş.';
