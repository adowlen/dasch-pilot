# Image check: rules set before any image was fetched (Dec 25, 07:23)

- **What is checked:** the one reported fade and two decoys, which are survey stars of like brightness with no reported fade, in the same years. SHA-256 of the list: `72544637e2f9896e8e987fb0633d41f413025452198326da2fcc107fc6d74c29`
- **Measurement:** `image_check.py`, unchanged since Dec 24. It says REAL, NOT REAL or CANNOT TELL.
- **Two blind reviewers** each get three coded sheets of shuffled pictures. They don't know the stars, dates, groups, or that some sheets are decoys. For each picture they say whether the middle star is clearly fainter than in most of that sheet's pictures.
- **A reviewer supports a fade** if they mark at least 75% of the judged pictures from inside the dates as fainter, and at most 25% of those from outside, with at least 3 judged on each side. With fewer, the reviewer can't tell.
- **The fade counts as confirmed** only if the measurement says REAL and both reviewers support it. It's rejected if the measurement says NOT REAL, or if both reviewers could judge it and neither supports it. Anything else is "cannot tell" and is listed separately.
- The star's group is looked up only after this verdict.
