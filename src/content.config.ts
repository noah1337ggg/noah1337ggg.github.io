import { defineCollection } from "astro:content";
import { glob } from "astro/loaders";

const pages = defineCollection({
  loader: glob({
    base: "./content",
    pattern: "**/*.md",
    generateId: ({ entry }) => entry.replace(/\\.md$/, "")
  })
});

export const collections = { pages };
