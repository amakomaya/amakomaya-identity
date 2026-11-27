# Favicon package

Paste into the `<head>` of any Amakomaya website:

```html
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<meta name="theme-color" content="#002B5C">
```

| File | Size | Use |
| --- | --- | --- |
| `favicon.svg` | vector | Modern browsers |
| `favicon.ico` | 16, 32, 48 | Legacy browsers, Windows |
| `favicon-16.png`, `favicon-32.png`, `favicon-48.png` | px | Explicit PNG favicons |
| `apple-touch-icon.png` | 180 | iOS home screen |
| `icon-192.png`, `icon-512.png` | px | Android / PWA |
| `icon-maskable.svg`, `icon-maskable-512.png` | 512 | Android adaptive (maskable) |
