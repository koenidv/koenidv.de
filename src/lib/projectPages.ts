import type { CollectionEntry } from "astro:content";
import { getCollection } from "astro:content";

type Project = CollectionEntry<"projects">;

// Projects that already have a hand-built page under src/pages/projects/<slug>/
const HANDBUILT = new Set(["cultureonair", "fogofwar"]);

// Projects with less copy than this just link out; thin pages do more harm than good for SEO.
const MIN_WORDS = 40;

export function hasProjectPage(project: Project): boolean {
	if (HANDBUILT.has(project.slug) || project.data.hidden || project.data.draft) return false;
	return project.body.split(/\s+/).filter(Boolean).length >= MIN_WORDS;
}

/** Internal page if the project has one, otherwise the external link. */
export function projectHref(project: Project): string {
	return hasProjectPage(project) ? `/projects/${project.slug}/` : project.data.link;
}

export async function getProjectPages(): Promise<Project[]> {
	return (await getCollection("projects")).filter(hasProjectPage);
}

/** Absolute-path og:image for a project, or undefined to fall back to the site default. */
export function projectSocialImage(project: Project): string | undefined {
	const image = project.data.image;
	if (!image || image.startsWith("http")) return undefined;
	return `/images/1200/${image}`;
}
