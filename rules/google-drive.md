# Google Drive rules

## Local CloudStorage hydration (macOS)

- **Check file flags before reading local Drive paths:** Inspect files under `~/Library/CloudStorage/GoogleDrive-*/` with `ls -lO` when reads fail or return invalid headers, because Google Drive for Desktop stores unhydrated cloud items as `dataless` FileProvider placeholders.
- **Enable macOS VFS materialization for `dataless` files:** Because background CLI processes inherit `IOPOL_MATERIALIZE_DATALESS_FILES_OFF` and receive `EDEADLK` (`resource deadlock avoided`) or truncated reads on `dataless` files, enable process-level materialization in Python before reading them so DriveFS hydrates the files on demand:

```python
import ctypes

ctypes.CDLL("/usr/lib/libSystem.B.dylib").setiopolicy_np(3, 0, 2)
```

- **Read normally once hydrated:** After `Path.read_bytes()` completes in a materialization-enabled process, the file is cached locally on disk and standard tools (`read_file`, `pdftotext -layout`, `pandoc`) can read it directly.

## Uploading files (`gwscli` vs. browser)

- **Avoid `--filePath` in non-interactive `gwscli` runs:** Do not pass `--filePath` to `gwscli drive create_file` in non-interactive runs, because Drive MCP resumable upload initiation fails with `400 MissingRequiredClientCapability` requiring interactive form elicitation.
- **Cap `--base64Content` uploads at ~760 KB:** Upload binary files up to ~760 KB with `gwscli drive create_file --base64Content=<base64> --contentMimeType=<mime> --disableConversionToGoogleType`, because macOS `ARG_MAX` (1 MB) rejects larger `--base64Content` command-line arguments with `Argument list too long`.
- **Use `browse` for larger uploads:** Upload files larger than ~760 KB through the Google Drive web UI in `browse` (`New` → `File upload` via `browse.upload()`), staging files temporarily in a `0700` subdirectory under `browse`'s `files.dir` and deleting the staged copies immediately after confirming upload completion.
