declare module 'astro:content' {
	interface Render {
		'.mdx': Promise<{
			Content: import('astro').MarkdownInstance<{}>['Content'];
			headings: import('astro').MarkdownHeading[];
			remarkPluginFrontmatter: Record<string, any>;
			components: import('astro').MDXInstance<{}>['components'];
		}>;
	}
}

declare module 'astro:content' {
	interface RenderResult {
		Content: import('astro/runtime/server/index.js').AstroComponentFactory;
		headings: import('astro').MarkdownHeading[];
		remarkPluginFrontmatter: Record<string, any>;
	}
	interface Render {
		'.md': Promise<RenderResult>;
	}

	export interface RenderedContent {
		html: string;
		metadata?: {
			imagePaths: Array<string>;
			[key: string]: unknown;
		};
	}
}

declare module 'astro:content' {
	type Flatten<T> = T extends { [K: string]: infer U } ? U : never;

	export type CollectionKey = keyof AnyEntryMap;
	export type CollectionEntry<C extends CollectionKey> = Flatten<AnyEntryMap[C]>;

	export type ContentCollectionKey = keyof ContentEntryMap;
	export type DataCollectionKey = keyof DataEntryMap;

	type AllValuesOf<T> = T extends any ? T[keyof T] : never;
	type ValidContentEntrySlug<C extends keyof ContentEntryMap> = AllValuesOf<
		ContentEntryMap[C]
	>['slug'];

	/** @deprecated Use `getEntry` instead. */
	export function getEntryBySlug<
		C extends keyof ContentEntryMap,
		E extends ValidContentEntrySlug<C> | (string & {}),
	>(
		collection: C,
		// Note that this has to accept a regular string too, for SSR
		entrySlug: E,
	): E extends ValidContentEntrySlug<C>
		? Promise<CollectionEntry<C>>
		: Promise<CollectionEntry<C> | undefined>;

	/** @deprecated Use `getEntry` instead. */
	export function getDataEntryById<C extends keyof DataEntryMap, E extends keyof DataEntryMap[C]>(
		collection: C,
		entryId: E,
	): Promise<CollectionEntry<C>>;

	export function getCollection<C extends keyof AnyEntryMap, E extends CollectionEntry<C>>(
		collection: C,
		filter?: (entry: CollectionEntry<C>) => entry is E,
	): Promise<E[]>;
	export function getCollection<C extends keyof AnyEntryMap>(
		collection: C,
		filter?: (entry: CollectionEntry<C>) => unknown,
	): Promise<CollectionEntry<C>[]>;

	export function getEntry<
		C extends keyof ContentEntryMap,
		E extends ValidContentEntrySlug<C> | (string & {}),
	>(entry: {
		collection: C;
		slug: E;
	}): E extends ValidContentEntrySlug<C>
		? Promise<CollectionEntry<C>>
		: Promise<CollectionEntry<C> | undefined>;
	export function getEntry<
		C extends keyof DataEntryMap,
		E extends keyof DataEntryMap[C] | (string & {}),
	>(entry: {
		collection: C;
		id: E;
	}): E extends keyof DataEntryMap[C]
		? Promise<DataEntryMap[C][E]>
		: Promise<CollectionEntry<C> | undefined>;
	export function getEntry<
		C extends keyof ContentEntryMap,
		E extends ValidContentEntrySlug<C> | (string & {}),
	>(
		collection: C,
		slug: E,
	): E extends ValidContentEntrySlug<C>
		? Promise<CollectionEntry<C>>
		: Promise<CollectionEntry<C> | undefined>;
	export function getEntry<
		C extends keyof DataEntryMap,
		E extends keyof DataEntryMap[C] | (string & {}),
	>(
		collection: C,
		id: E,
	): E extends keyof DataEntryMap[C]
		? Promise<DataEntryMap[C][E]>
		: Promise<CollectionEntry<C> | undefined>;

	/** Resolve an array of entry references from the same collection */
	export function getEntries<C extends keyof ContentEntryMap>(
		entries: {
			collection: C;
			slug: ValidContentEntrySlug<C>;
		}[],
	): Promise<CollectionEntry<C>[]>;
	export function getEntries<C extends keyof DataEntryMap>(
		entries: {
			collection: C;
			id: keyof DataEntryMap[C];
		}[],
	): Promise<CollectionEntry<C>[]>;

	export function render<C extends keyof AnyEntryMap>(
		entry: AnyEntryMap[C][string],
	): Promise<RenderResult>;

	export function reference<C extends keyof AnyEntryMap>(
		collection: C,
	): import('astro/zod').ZodEffects<
		import('astro/zod').ZodString,
		C extends keyof ContentEntryMap
			? {
					collection: C;
					slug: ValidContentEntrySlug<C>;
				}
			: {
					collection: C;
					id: keyof DataEntryMap[C];
				}
	>;
	// Allow generic `string` to avoid excessive type errors in the config
	// if `dev` is not running to update as you edit.
	// Invalid collection names will be caught at build time.
	export function reference<C extends string>(
		collection: C,
	): import('astro/zod').ZodEffects<import('astro/zod').ZodString, never>;

	type ReturnTypeOrOriginal<T> = T extends (...args: any[]) => infer R ? R : T;
	type InferEntrySchema<C extends keyof AnyEntryMap> = import('astro/zod').infer<
		ReturnTypeOrOriginal<Required<ContentConfig['collections'][C]>['schema']>
	>;

	type ContentEntryMap = {
		"codon": {
"alloy.mdx": {
	id: "alloy.mdx";
  slug: "alloy";
  body: string;
  collection: "codon";
  data: InferEntrySchema<"codon">
} & { render(): Render[".mdx"] };
"chain.mdx": {
	id: "chain.mdx";
  slug: "chain";
  body: string;
  collection: "codon";
  data: InferEntrySchema<"codon">
} & { render(): Render[".mdx"] };
"chains-to-try.mdx": {
	id: "chains-to-try.mdx";
  slug: "chains-to-try";
  body: string;
  collection: "codon";
  data: InferEntrySchema<"codon">
} & { render(): Render[".mdx"] };
"chord-presets.mdx": {
	id: "chord-presets.mdx";
  slug: "chord-presets";
  body: string;
  collection: "codon";
  data: InferEntrySchema<"codon">
} & { render(): Render[".mdx"] };
"chord.mdx": {
	id: "chord.mdx";
  slug: "chord";
  body: string;
  collection: "codon";
  data: InferEntrySchema<"codon">
} & { render(): Render[".mdx"] };
"clock.mdx": {
	id: "clock.mdx";
  slug: "clock";
  body: string;
  collection: "codon";
  data: InferEntrySchema<"codon">
} & { render(): Render[".mdx"] };
"controls.mdx": {
	id: "controls.mdx";
  slug: "controls";
  body: string;
  collection: "codon";
  data: InferEntrySchema<"codon">
} & { render(): Render[".mdx"] };
"dusk.mdx": {
	id: "dusk.mdx";
  slug: "dusk";
  body: string;
  collection: "codon";
  data: InferEntrySchema<"codon">
} & { render(): Render[".mdx"] };
"env.mdx": {
	id: "env.mdx";
  slug: "env";
  body: string;
  collection: "codon";
  data: InferEntrySchema<"codon">
} & { render(): Render[".mdx"] };
"faq.mdx": {
	id: "faq.mdx";
  slug: "faq";
  body: string;
  collection: "codon";
  data: InferEntrySchema<"codon">
} & { render(): Render[".mdx"] };
"flute.mdx": {
	id: "flute.mdx";
  slug: "flute";
  body: string;
  collection: "codon";
  data: InferEntrySchema<"codon">
} & { render(): Render[".mdx"] };
"fuzzy.mdx": {
	id: "fuzzy.mdx";
  slug: "fuzzy";
  body: string;
  collection: "codon";
  data: InferEntrySchema<"codon">
} & { render(): Render[".mdx"] };
"glass.mdx": {
	id: "glass.mdx";
  slug: "glass";
  body: string;
  collection: "codon";
  data: InferEntrySchema<"codon">
} & { render(): Render[".mdx"] };
"haze.mdx": {
	id: "haze.mdx";
  slug: "haze";
  body: string;
  collection: "codon";
  data: InferEntrySchema<"codon">
} & { render(): Render[".mdx"] };
"hotpot.mdx": {
	id: "hotpot.mdx";
  slug: "hotpot";
  body: string;
  collection: "codon";
  data: InferEntrySchema<"codon">
} & { render(): Render[".mdx"] };
"instruments.mdx": {
	id: "instruments.mdx";
  slug: "instruments";
  body: string;
  collection: "codon";
  data: InferEntrySchema<"codon">
} & { render(): Render[".mdx"] };
"jacks.mdx": {
	id: "jacks.mdx";
  slug: "jacks";
  body: string;
  collection: "codon";
  data: InferEntrySchema<"codon">
} & { render(): Render[".mdx"] };
"lfo.mdx": {
	id: "lfo.mdx";
  slug: "lfo";
  body: string;
  collection: "codon";
  data: InferEntrySchema<"codon">
} & { render(): Render[".mdx"] };
"mala.mdx": {
	id: "mala.mdx";
  slug: "mala";
  body: string;
  collection: "codon";
  data: InferEntrySchema<"codon">
} & { render(): Render[".mdx"] };
"melody.mdx": {
	id: "melody.mdx";
  slug: "melody";
  body: string;
  collection: "codon";
  data: InferEntrySchema<"codon">
} & { render(): Render[".mdx"] };
"memory.mdx": {
	id: "memory.mdx";
  slug: "memory";
  body: string;
  collection: "codon";
  data: InferEntrySchema<"codon">
} & { render(): Render[".mdx"] };
"mixer.mdx": {
	id: "mixer.mdx";
  slug: "mixer";
  body: string;
  collection: "codon";
  data: InferEntrySchema<"codon">
} & { render(): Render[".mdx"] };
"mod.mdx": {
	id: "mod.mdx";
  slug: "mod";
  body: string;
  collection: "codon";
  data: InferEntrySchema<"codon">
} & { render(): Render[".mdx"] };
"model.mdx": {
	id: "model.mdx";
  slug: "model";
  body: string;
  collection: "codon";
  data: InferEntrySchema<"codon">
} & { render(): Render[".mdx"] };
"ouros.mdx": {
	id: "ouros.mdx";
  slug: "ouros";
  body: string;
  collection: "codon";
  data: InferEntrySchema<"codon">
} & { render(): Render[".mdx"] };
"page-map.mdx": {
	id: "page-map.mdx";
  slug: "page-map";
  body: string;
  collection: "codon";
  data: InferEntrySchema<"codon">
} & { render(): Render[".mdx"] };
"patch-ideas.mdx": {
	id: "patch-ideas.mdx";
  slug: "patch-ideas";
  body: string;
  collection: "codon";
  data: InferEntrySchema<"codon">
} & { render(): Render[".mdx"] };
"quant.mdx": {
	id: "quant.mdx";
  slug: "quant";
  body: string;
  collection: "codon";
  data: InferEntrySchema<"codon">
} & { render(): Render[".mdx"] };
"quick-start.mdx": {
	id: "quick-start.mdx";
  slug: "quick-start";
  body: string;
  collection: "codon";
  data: InferEntrySchema<"codon">
} & { render(): Render[".mdx"] };
"rhythm.mdx": {
	id: "rhythm.mdx";
  slug: "rhythm";
  body: string;
  collection: "codon";
  data: InferEntrySchema<"codon">
} & { render(): Render[".mdx"] };
"sections.mdx": {
	id: "sections.mdx";
  slug: "sections";
  body: string;
  collection: "codon";
  data: InferEntrySchema<"codon">
} & { render(): Render[".mdx"] };
"slim-pages.mdx": {
	id: "slim-pages.mdx";
  slug: "slim-pages";
  body: string;
  collection: "codon";
  data: InferEntrySchema<"codon">
} & { render(): Render[".mdx"] };
"slim-playing.mdx": {
	id: "slim-playing.mdx";
  slug: "slim-playing";
  body: string;
  collection: "codon";
  data: InferEntrySchema<"codon">
} & { render(): Render[".mdx"] };
"slim.mdx": {
	id: "slim.mdx";
  slug: "slim";
  body: string;
  collection: "codon";
  data: InferEntrySchema<"codon">
} & { render(): Render[".mdx"] };
"song.mdx": {
	id: "song.mdx";
  slug: "song";
  body: string;
  collection: "codon";
  data: InferEntrySchema<"codon">
} & { render(): Render[".mdx"] };
"source.mdx": {
	id: "source.mdx";
  slug: "source";
  body: string;
  collection: "codon";
  data: InferEntrySchema<"codon">
} & { render(): Render[".mdx"] };
"tatami.mdx": {
	id: "tatami.mdx";
  slug: "tatami";
  body: string;
  collection: "codon";
  data: InferEntrySchema<"codon">
} & { render(): Render[".mdx"] };
"the-panel.mdx": {
	id: "the-panel.mdx";
  slug: "the-panel";
  body: string;
  collection: "codon";
  data: InferEntrySchema<"codon">
} & { render(): Render[".mdx"] };
"tri-delay.mdx": {
	id: "tri-delay.mdx";
  slug: "tri-delay";
  body: string;
  collection: "codon";
  data: InferEntrySchema<"codon">
} & { render(): Render[".mdx"] };
"twang.mdx": {
	id: "twang.mdx";
  slug: "twang";
  body: string;
  collection: "codon";
  data: InferEntrySchema<"codon">
} & { render(): Render[".mdx"] };
"two-channels.mdx": {
	id: "two-channels.mdx";
  slug: "two-channels";
  body: string;
  collection: "codon";
  data: InferEntrySchema<"codon">
} & { render(): Render[".mdx"] };
"vega.mdx": {
	id: "vega.mdx";
  slug: "vega";
  body: string;
  collection: "codon";
  data: InferEntrySchema<"codon">
} & { render(): Render[".mdx"] };
"view.mdx": {
	id: "view.mdx";
  slug: "view";
  body: string;
  collection: "codon";
  data: InferEntrySchema<"codon">
} & { render(): Render[".mdx"] };
"voices.mdx": {
	id: "voices.mdx";
  slug: "voices";
  body: string;
  collection: "codon";
  data: InferEntrySchema<"codon">
} & { render(): Render[".mdx"] };
"volvox.mdx": {
	id: "volvox.mdx";
  slug: "volvox";
  body: string;
  collection: "codon";
  data: InferEntrySchema<"codon">
} & { render(): Render[".mdx"] };
"zephyr.mdx": {
	id: "zephyr.mdx";
  slug: "zephyr";
  body: string;
  collection: "codon";
  data: InferEntrySchema<"codon">
} & { render(): Render[".mdx"] };
};

	};

	type DataEntryMap = {
		
	};

	type AnyEntryMap = ContentEntryMap & DataEntryMap;

	export type ContentConfig = typeof import("../../src/content/config.js");
}
