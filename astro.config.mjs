import { defineConfig } from "astro/config";
import netlify from '@astrojs/netlify';
import tailwind from "@astrojs/tailwind";
import mdx from "@astrojs/mdx";
import sitemap from "@astrojs/sitemap";

// Keep in sync with Disallow rules in public/robots.txt
const NOT_INDEXED = ["/copytext", "/random", "/admin", "/apps", "/sph"];
// Has a noindex tag instead of a robots.txt rule, which would advertise it
const UNLISTED = ["/projects/cultureonair-unity"];

// https://astro.build/config
export default defineConfig({
	output: "hybrid",
	site: "https://koeni.dev",
	compressHTML: true,
	// Preload internal pages when a link is hovered or focused (touchstart on mobile)
	prefetch: { prefetchAll: true, defaultStrategy: "hover" },
	publicDir: "public",
	srcDir: "src",
	adapter: netlify(),
	integrations: [
		// main.scss already declares @tailwind base/components/utilities —
		// applyBaseStyles would ship that same base layer a second time.
		tailwind({ applyBaseStyles: false }),
		mdx(),
		sitemap({
			filter: (page) => {
				const path = new URL(page).pathname;
				return ![...NOT_INDEXED, ...UNLISTED].some((p) => path === p || path.startsWith(p + "/"));
			}
		})
	]
});