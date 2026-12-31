import temml from 'temml';

export function toMathML(latex: string): string {
	return temml.renderToString(latex, { displayMode: true, throwOnError: true, strict: true });
}
