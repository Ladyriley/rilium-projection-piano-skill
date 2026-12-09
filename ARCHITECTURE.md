# Public architecture

The image sensor sees camera pixels, while the projector uses its own display coordinates. Four measured tabletop corners (TL, TR, BR, BL) define a homography from the original unmirrored camera frame to normalized table coordinates `[0,1) × [0,1)`. Key assignment follows that transform. Black keys take priority only in the short upper region. Out-of-bounds points yield no note.

A tracked finger over a key may be hovering. An independent contact signal and a per-finger state machine must gate note-on before a physical touch claim. The paid workflow includes camera tracking, audio/MIDI demonstration, contact validation design, hardware selection and acceptance criteria.
