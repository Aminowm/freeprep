/** Address of the site. On Vercel the production domain is known without any setting. */
const vercel = process.env.VERCEL_PROJECT_PRODUCTION_URL
export const SITE = process.env.NEXT_PUBLIC_SITE_URL || (vercel ? `https://${vercel}` : 'http://localhost:3000')
