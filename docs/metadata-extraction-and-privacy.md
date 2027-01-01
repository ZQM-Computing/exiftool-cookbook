# Metadata extraction and privacy handling

ExifTool reads and writes metadata in images and many other file formats:
EXIF camera settings, GPS coordinates, timestamps, IPTC and XMP fields, and
format-specific tags. This page describes extracting that metadata
reliably, interpreting it without overclaiming, and handling the privacy
consequences of location data. It complements the offline pattern in this
repository, which converts bundled GPS and date fields into an ISO-style
record using the Python standard library. The ExifTool binary, its version,
and operations on real files are not validated by this repository, so verify
behavior against the release you install and files you are authorized to
examine.

## Extract structured output, not screen text

For any scripted use, request structured output rather than parsing the
human-readable listing. JSON output gives one object per file with tag names
as keys, which survives values containing colons, spaces, and newlines:

```bash
exiftool -json -time:all -GPS:all -EXIF:all photo.jpg
```

Decide which tag groups you need instead of dumping everything by default.
A full dump is useful for exploring an unfamiliar file, but production
extraction should name its fields, so a format change or a new tag does not
silently alter downstream records. Use the numeric-value option where a tag
has both a human label and a coded value, and record which form you stored;
mixing labelled and numeric values for the same field across a dataset makes
later analysis unreliable. For large batches, the stay-open mode or a single
invocation over a directory avoids process startup cost per file, and writing
output to a file with a defined encoding avoids console code-page surprises
on some platforms.

## Dates and coordinates need interpretation

Metadata timestamps are notoriously ambiguous. A capture time may be local
time with a separate offset tag, may lack any zone, or may have been set by a
camera clock that was simply wrong. Modification and digitization times
describe different events from capture time. Preserve the raw values, store
your interpreted value separately with the assumption you made, and never
silently treat a zone-less timestamp as UTC. Sub-second tags, where present,
matter when ordering burst photographs.

GPS tags require the same care. Latitude and longitude arrive as degrees,
minutes, and seconds with hemisphere references, or as signed decimal values
depending on output options. Altitude has its own reference tag distinguishing
above from below sea level, and the GPS timestamp is UTC while the camera
clock may not be. Convert once, in tested code, to signed decimal degrees,
and validate ranges: latitude beyond ninety degrees or a longitude sign that
places a known site in the wrong ocean indicates a conversion bug, not a
discovery. The offline fixture in this repository exercises exactly this
kind of conversion, which is where it should be tested before real files are
involved.

Absence of GPS data proves little. Many devices and applications strip
location on export or sharing, and many photographs were never geotagged.
Conversely, presence of coordinates shows what the device recorded, which can
be stale, coarse, or deliberately set. Treat metadata as a claim by the file,
to be corroborated when conclusions matter, not as ground truth.

## Writing and stripping metadata

ExifTool can write tags and remove them, and both operations modify files.
Work on copies, keep originals untouched, and verify the result by reading
the copy back. When stripping metadata before publication, remove the groups
that carry location, device serial numbers, and personal fields, then check
what remains, including embedded thumbnails and maker-note data that can
retain information after the obvious tags are gone. Some formats and
containers hold metadata in places a single pass does not reach, so the
verification read is not optional. Also consider the file name and directory
structure, which can reveal as much as a tag.

Writing descriptive metadata, such as titles, captions, and rights fields,
should follow one documented convention for the collection, using widely
supported fields rather than a mixture of overlapping standards that
different tools read differently. Record who wrote the metadata and when, in
the fields provided for that purpose, so later users can distinguish original
capture data from later annotation.

## Privacy, authorization, and retention

Location metadata about people is sensitive even when the photograph is
shared willingly. Extract and retain coordinates only for a defined purpose,
restrict access to extracted records, and aggregate or coarsen locations
before wider distribution: a map of exact capture points for a private
collection should not circulate because a spreadsheet was forwarded. Apply
the same thinking to device serial numbers and owner fields, which can link
files across contexts. Only examine files you own or are authorized to
process, and respect the terms under which shared material was provided.

Operationally, pin the ExifTool version used for a batch and record it with
the output, because tag definitions and decoding improve between releases
and results can differ. Keep extraction scripts under version control with
fixture tests covering hemisphere handling, missing tags, malformed dates,
and files with no metadata at all. Log per-file failures rather than aborting
a batch on the first corrupt file, and report how many files produced no
usable record. A metadata pipeline that states its assumptions, preserves raw
values, and verifies its writes will support both analysis and publication;
one that treats tags as unquestionable facts will eventually embarrass its
operator.
