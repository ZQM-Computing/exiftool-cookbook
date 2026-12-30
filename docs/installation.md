# Installation and runtime prerequisites

## Offline pattern

The bundled metadata fixture is transformed with Python's standard library. It does not require ExifTool, sample files, or network access:

```bash
python examples/pattern.py
python -m unittest discover -s tests -v
```

## Optional ExifTool binary

Live metadata extraction requires the ExifTool command-line binary. Install it from the official [ExifTool distribution page](https://exiftool.org/) or a trusted OS package manager, selecting the correct release for the target OS. Record the exact version and package source; ExifTool is a separate native executable and is not installed by the Python standard library.

Verify:

```bash
exiftool -ver
```

On Windows, ensure the executable directory is on PATH or use its explicit path. On macOS/Linux, verify the package's Perl/runtime requirements as described by the vendor/distribution.

Metadata may contain precise GPS coordinates, device identifiers, timestamps, names, and other sensitive information. Use synthetic or authorized files, minimize exported fields, and review outputs before sharing. Never bulk-strip or rewrite original evidence without preserving an untouched source copy and recording the operation.

**Status: offline fixture runnable; ExifTool binary install and real-file metadata operations remain unverified.**
