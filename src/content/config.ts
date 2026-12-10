import { defineCollection, z } from 'astro:content';

// The Codon manual (src/content/codon/<slug>.mdx), at /codon/<slug>/.
// `group` places a page in the rail; `order` sorts within the whole manual; `hue` colors its accents (a panel button's,
// an instrument's gem or an effect's, src/data/codon/hues.json); `module` says which panel it is about.
// `figures` lists the page's screen captures: `name` is the capture's slot (a shot name from Codon's shot scripts),
// `caption` is shown under it. Place each with <Figure name="..." />.
const slot = z.string().regex(/^[a-z0-9]+(-[a-z0-9]+)*$/, 'slot names are lower-case words joined by -');
const codon = defineCollection({
  type: 'content',
  schema: z.object({
    title: z.string(),
    group: z.enum(['Start', 'Sound', 'Instruments', 'Effects', 'Sequence', 'Keep', 'Codon Slim', 'Reference']),
    order: z.number(),
    summary: z.string(),
    hue: z.string().default('copper'),
    module: z.enum(['desktop', 'slim', 'both']).default('desktop'),
    figures: z.array(z.object({ name: slot, caption: z.string() })).default([]),
  }),
});

export const collections = { codon };
