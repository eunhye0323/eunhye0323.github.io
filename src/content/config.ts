import { defineCollection, z } from 'astro:content';

const projects = defineCollection({
  type: 'content',
  schema: z.object({
    title: z.string(),
    titleKo: z.string().optional(),
    date: z.coerce.date(),
    categories: z.array(z.string()).default([]),
    thumbnail: z.string(),
    summary: z.string().optional(),
    badge: z.string().default('Project'),
    periodEn: z.string().optional(),
    periodKo: z.string().optional(),
    externalUrl: z.string().optional(),
    section: z.enum(['multimodal', 'research', 'hci']),
    shortTitle: z.string().optional(),
    shortTitleKo: z.string().optional(),
    roleEn: z.string().optional(),
    roleKo: z.string().optional(),
    stack: z.array(z.string()).default([]),
    resultEn: z.string().optional(),
    resultKo: z.string().optional(),
    contribution: z.number().min(0).max(100).optional(),
    hidden: z.boolean().default(false),
  }),
});

export const collections = { projects };
