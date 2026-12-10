import { defineConfig } from 'astro/config'
import mdx from '@astrojs/mdx'

// SITE and BASE can be set at build time without editing this file, e.g. a preview export to open anywhere:
//   BASE=/ npm run build      (then serve dist/ with any static server)
const SITE = process.env.SITE ?? 'https://codygeary.github.io'
const BASE = process.env.BASE ?? '/CV-Funk-Manual'

export default defineConfig({
  site: SITE,
  base: BASE,
  trailingSlash: 'always',
  integrations: [mdx()],   // (MDX: the Codon manual's pages, Markdown with components; the main page is plain Astro)
})
