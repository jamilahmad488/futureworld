import { defineCollection, z } from 'astro:content';

const research = defineCollection({
  type: 'content',
  schema: z.object({
    title: z.string(),
    domain: z.string(),
    category: z.string(),
    date: z.date(),
    summary: z.string(),
    author: z.string(),
  }),
});

const products = defineCollection({
  type: 'content',
  schema: z.object({
    title: z.string(),
    tagline: z.string(),
    price: z.string(),
    description: z.string(),
    file: z.string().optional(), // The uploaded software
    image: z.string().optional(),
  }),
});

export const collections = { research, products };
