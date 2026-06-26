# Atalariq — Brand Assets

The **leaf-A monogram** (Atalariq + Wana leaf) is the primary logo. Generated from the
locked vector master; colors are the Wana design tokens.

## Colors

| Token          | Hex       | Use                       |
| -------------- | --------- | ------------------------- |
| Accent (light) | `#2d6e3f` | Mark on light backgrounds |
| Accent (dark)  | `#7abb87` | Mark on dark backgrounds  |
| Paper          | `#fffcf0` | Light background          |
| Dark           | `#282828` | Dark background           |

## Typography

- **Wordmark:** [Fraunces](https://fonts.google.com/specimen/Fraunces) — SIL OFL, free for any use.

## Files

- `favicon.svg` — adaptive (green on light, sage on dark via `prefers-color-scheme`)
- `favicon.ico` — 16/32/48 multi-resolution
- `icons/` — PWA icons (192/512), `apple-touch-icon` (180), `maskable-512`, raw `mark-*.svg`
- `avatars/` — 512×512 light/dark (square + circle preview)
- `lockups/` — mark + wordmark, horizontal & stacked, light/dark
- `social/` — OG, X, LinkedIn, GitHub banners
- `site.webmanifest` — PWA manifest

## HTML snippet

```html
<link rel="icon" href="/favicon.svg" type="image/svg+xml" />
<link rel="icon" href="/favicon.ico" sizes="any" />
<link rel="apple-touch-icon" href="/apple-touch-icon.png" />
<link rel="manifest" href="/site.webmanifest" />
<meta property="og:image" content="/og-1200x630.png" />
```

## License

Brand marks © Atalariq. Fraunces is licensed under the SIL Open Font License 1.1.
