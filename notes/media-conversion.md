# Media conversion

Convert screenshots and recordings with `ffmpeg` before committing them. Never commit GIFs.

## Screenshots

WebP, quality 85:

```
ffmpeg -i shot.png -c:v libwebp -quality 85 shot.webp
```

## Recordings

Record at most 1920 px wide, 30 fps, 5-20 s per clip. Scale to 1280 px, drop the audio.

MP4 (H.264), plays everywhere:

```
ffmpeg -i rec.mp4 -vf scale=1280:-2,fps=30 -an -c:v libx264 -crf 26 -preset slow -movflags +faststart out.mp4
```

WebM (AV1), 30-50% smaller:

```
ffmpeg -i rec.mp4 -vf scale=1280:-2,fps=30 -an -c:v libaom-av1 -crf 35 -b:v 0 -cpu-used 4 out.webm
```

## On the page

```html
<video autoplay muted loop playsinline>
  <source src="/assets/media/out.webm" type="video/webm">
  <source src="/assets/media/out.mp4" type="video/mp4">
</video>
```

Lower `-crf` or raise `-quality` for better quality at a larger size.
