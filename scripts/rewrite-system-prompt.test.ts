import { expect, test } from "bun:test";
import { rewriteAll } from "./rewrite-system-prompt";

const options = { chunkSize: 3, concurrency: 1, limit: 0 };
const sentence = "Please use `edit` for each change that you make.";
const replacement = "Use `edit` for every change.";

test.each([
	['{{#has tools "edit"}}', "{{/has}}"],
	['{% if "edit" in tools %}', "{% endif %}"],
	['{%- if delimiter == "%}" -%}', "{%- endif -%}"],
])("rewrites prose without changing its wrapping tags: %s", async (open, close) => {
	const { content } = await rewriteAll(
		open + sentence + close,
		async items => new Map(items.map(item => [item.id, replacement])),
		options,
	);
	expect(content).toBe(open + replacement + close);
});

test("keeps the original line if a rewrite drops inline control tags", async () => {
	const line = 'For every change, {% if "edit" in tools %}use `edit`{% endif %} when available.';
	const { content } = await rewriteAll(
		line,
		async items => new Map(items.map(item => [item.id, replacement])),
		options,
	);

	expect(content).toBe(line);
});
