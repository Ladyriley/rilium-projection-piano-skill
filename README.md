# RILIUM DIY Interactive Projection Piano

An experimental projected tabletop keyboard. **Physical tabletop touch has not been verified.** Historical hand tracking and synthesized sound existed, but key accuracy was poor.

Architecture: camera → two-hand landmarks → four-point tabletop transform → normalized key mapping → independently validated contact event → polyphonic sound/MIDI. The public `examples/geometry.py` and `tests/test_geometry.py` cover coordinate correction. Run `python -m unittest discover -s tests -v` with Python 3.11. `ARCHITECTURE.md` and `assets/demo-illustration.svg` describe and illustrate the design; the image is a mockup, not a live touch capture.

Full $5 Agensi package: macOS setup, camera and sound demonstration, hardware tiers, contact-state design, acceptance checklist and troubleshooting. **Agensi listing is pending review; a public product link will be added once available.** SKU `RILIUM-SKILL-TP-001`, version `1.0.0`.
