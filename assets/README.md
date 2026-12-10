# assets

The two cards on the profile page are plain SVG files, not third-party images:

- `stats.svg` - the numbers card (repositories / commits / languages / papers)
- `languages.svg` - the language split bar
- `generate.py` - regenerates both files; edit `DATA` at the top and run `python assets/generate.py`

Keeping them local means the cards cannot break when an external service goes down,
and the design can be tuned to match whatever layout the profile uses.
