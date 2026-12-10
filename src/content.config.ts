import { defineCollection, z } from 'astro:content';
import { glob } from 'astro/loaders';

const products = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/products' }),
  schema: z.object({
    title: z.string(),
    description: z.string(),
    status: z.enum(['active', 'pre-release', 'archived']).default('active'),
    price: z.string(),
    trial: z.string(),
    features: z.array(z.string()),
    systemRequirements: z.array(z.string()),
    heroImage: z.string().optional(),
  }),
});

const research = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/research' }),
  schema: z.object({
    title: z.string(),
    domain: z.enum(['climate', 'ai', 'geopolitics', 'energy', 'futures']),
    publishDate: z.date(),
    summary: z.string(),
    reportId: z.string(),
  }),
});

const docs = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/docs' }),
  schema: z.object({
    title: z.string(),
    publishDate: z.date().optional(),
  }),
});

export const collections = {
  products,
  research,
  docs,
};
