# escapefit-detection-spike
## Pages

- `index.html`: detection test page (calibrate, run trials, download CSV and trace).
- `game.html`: first-person game loop prototype. Add `?debug` to the address to see live movement values and use Space as a rep.
- `game.template.html` + `build.py`: `game.html` is built from the template by injecting the detector logic from `index.html`. Run `python3 build.py` after changing detectors.
