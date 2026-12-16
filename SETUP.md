# Install your new profile

1. Open https://github.com/stephinliji/stephinliji.
2. Replace the repository's root README.md with the README.md in this package.
3. Upload the entire assets folder at the root, preserving its name and filenames.
4. Commit the changes, then open https://github.com/stephinliji.

The package uses local images. Uploading only README.md will leave missing images.

## What's included

- README.md — complete profile, ready to upload.
- assets/generative-banner.gif — custom looping banner, 1200 × 460.
- assets/generative-banner.png — still alternative for the banner.
- assets/fixbot-cover.png — custom project cover; an illustration, not an app screenshot.
- assets/linkedin.svg, email.svg, repositories.svg — local navigation buttons.
- assets/footer.svg — matching footer.
- preview.html — local layout preview. Open it in a browser. GitHub supplies its own typography and spacing; this is a visual approximation, not an embedded webpage.
- tools/render_assets.py — editable source for the banner and project cover.

You only need README.md and assets/ on GitHub. Keep SETUP.md, preview.html, and tools/ locally if you prefer.

## Edit the content

All body copy, project descriptions, tool lists, and contact links are editable in README.md. The four items in “Exploring next” are interests, not claims of completed projects. FIXBOT copy follows the repository's current documentation; no performance metrics or professional credentials were added.

The visible headline uses the Generative AI Specialist title you requested. The introductory copy preserves your machine learning engineer background.

## Prefer a still banner?

In README.md, change assets/generative-banner.gif to assets/generative-banner.png. The animation is a slow continuous loop with no flashing. The still image preserves the complete design.

## Edit the artwork

The Python renderer uses Pillow and NumPy. Install them with `python -m pip install pillow numpy` and run `python tools/render_assets.py`. Supply your local font files through the PROFILE_SANS_REGULAR, PROFILE_SANS_BOLD, PROFILE_DISPLAY_BOLD, and PROFILE_MONO environment variables; otherwise it uses the packaged environment's font locations when available and falls back to DejaVu Sans/Mono. No API key is needed.

The profile's images do not depend on external badge, chart, typing, or stats services. Buttons link directly to your public contact and repository pages.
