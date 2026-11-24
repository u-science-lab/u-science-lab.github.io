# U-Science website

https://u-science-lab.github.io/

The U-Science homepage (Projects, Mission, About), featuring U-FISH, U-Probe and U-Chrom, in the same
glass style as the U-Align release page (u-align.u-science.org). Project summaries
are based on their repository READMEs and official documentation:

- U-FISH: https://github.com/u-science-lab/U-FISH and https://u-fish.readthedocs.io/en/latest/
- U-Probe: https://github.com/u-science-lab/U-Probe and https://www.u-probe.org/
- U-Chrom: https://github.com/u-science-lab/U-Chrom and https://u-chrom-docs.u-science.org

## Edit and preview

Edit `index.html` and `site.css`. Keep the words few and link to the projects'
own sites for details. The icon is the GitHub organization avatar. The three
project illustrations are concept illustrations generated with
`openai/gpt-image-2.6-sunburst` (transparent background, so they work in light
and dark); `tools/illustrations/gen.sh` holds the prompts and regenerates the
originals into the ignored `art_src/`. Provenance is in `assets/projects/SOURCES.txt`.

```sh
node build.mjs
node --test tests/site.test.mjs
python3 -m http.server 8090 --directory _site
```

Open http://localhost:8090/. Check desktop and narrow layouts before pushing.
The Pages workflow deploys an explicit list of public files on a push to `main`.
Each stylesheet gets a content-hashed filename, so new markup never depends on
a stale cached stylesheet. Illustrations use compressed WebP files and load
lazily, with descriptive alternative text.
