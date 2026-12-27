# Il video — The video

`scena.html` is the whole video: a page whose content depends only on the time. Open `scena.html#en` or `scena.html#it` in a browser to watch it, press space to pause, add `?t=28` before the `#` to start at 28 seconds.

- `testi.js`: every word, in both languages. The terminal output is the real output of the program.
- `scena.js`: drawings and timing.
- `registro.js`: one bit per ISO standard, for the picture of the register.
- `registra.mjs`: records it with Edge or Chrome and ffmpeg, frame by frame: `node video/registra.mjs en manuale-en.mp4`.

It needs Node 22 or later and ffmpeg. The drawings use the Bahnschrift font of Windows; elsewhere the browser falls back to a similar one.
