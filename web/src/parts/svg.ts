/** SVG files as text, by the name of the file, ready to stand in the page itself. */
export const byName = (files: Record<string, string>): Record<string, string> =>
  Object.fromEntries(
    Object.entries(files).map(([path, svg]) => [
      path.split('/').at(-1)!.replace('.svg', ''),
      svg.replace(' xmlns="http://www.w3.org/2000/svg"', '').replace(/ color="#\w+"/, '').trim(),
    ]),
  );
