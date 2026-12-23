# Night bedroom

A 40-second vertical film seen through one person's eyes: a phone in bed, a memory, a laptop, 60 days of study, good news. Made in Blender with code only. No models, no photos.

## Run it

You need Blender 4.3, and Python 3 with numpy, scipy, scikit-image and pillow. It was made on a Mac with Metal; on another machine change `METAL` in `still.py`.

```sh
cd scenes/night-bedroom
./render_all.sh          # makes the hands and curves first, then every frame into film/full
```

It is slow: about 7 seconds a frame on an M1 Pro, 1,122 frames. Stop it any time and run it again, finished frames are skipped. For one quick picture, after the first step of `render_all.sh` has made the hands:

```sh
ONLY=1100 blender -b --factory-startup -P film.py -- offer test 8 30
```

## What each file does

| File | What it does |
|---|---|
| `hand.py`, `hand2.py` | The hands: joint positions, then skin. `hand2.py` takes angles, so new poses are one line. |
| `still.py` | The room, the phone, the lights and the camera |
| `shot1.py`, `act1.py` | The thumb scroll: the feed moves with the thumb while it touches the glass |
| `actA.py` | The camera, phone and swipe curves for the first 17 seconds |
| `board.py` | Every other set: laptop, desk, window, call |
| `film.py` | The acting and the render, scene by scene |
| `placeholders.py` | Draws plain laptop pages. The original showed the Halve app, which is not included. |
| `screens/`, `app/`, `*.png` | The phone screens, faces and call pictures, all drawn by code. The news post is made up. |

Blinks, subtitles, voices and music are added after the render and are not included.

The idea of building hands from bones and blended shapes was learnt from [squirrel-view](https://github.com/Zambrini/squirrel-view-opus-5-6) (MIT). The code here is our own.
