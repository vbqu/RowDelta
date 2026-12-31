# CSV Diff · RowDelta

**Compare two CSV exports by ID, even when the rows move.** A local utility by [vbqu](https://github.com/vbqu).

[Download RowDelta](https://github.com/vbqu/csv-diff/archive/refs/heads/main.zip)

![Inventory comparison with old and new values highlighted](preview.png)

## A quick example

Your supplier sends a new price list. The rows have been reordered and a few products disappeared. Open both files and select the SKU column. RowDelta lines up the records, highlights individual changed cells and separates additions from removals.

1. Choose the older file under **Before** and the newer one under **After**.
2. Select a shared column with unique, nonempty values in each file.
3. Filter by status or search across both versions.
4. **Export CSV** downloads every matching record across all pages as a field-level report. Changed records include only changed fields. Other statuses include all fields. The existence flags distinguish an absent column from an empty value.

## Comparison rules

- UTF-8 CSV and TSV, up to 8 MB, 150 columns and 50,000 records per file. Delimiters are inferred from the header. Commas, semicolons and tabs are supported.
- Quoted fields can contain delimiters, doubled quotes and newlines. Line endings are normalized. Header names are trimmed and must be unique.
- Comparisons use exact text. The IDs 01 and 1 are distinct. A changed ID appears as a removal and an addition.
- Added or removed columns count as differences. Column order does not matter.
- Export is limited to 150,000 field rows. Values starting with formula-like characters, including negative numbers, are prefixed with an apostrophe in the report. Source files are never modified.

The browser test checks reordered columns, multiline text, duplicate IDs, filtered exports, Unicode and a narrow viewport.

## Install or use offline

Extract the [source ZIP](https://github.com/vbqu/csv-diff/archive/refs/heads/main.zip) and open **index.html** directly in a modern browser. No build step or runtime dependencies. The interface processes your files in memory. It makes no network requests.

On Windows, you can optionally run **Install.cmd** from the extracted folder to install a copy for your user and add a Start menu entry. The scripts are unsigned. To uninstall, delete these paths.

- `%LOCALAPPDATA%\Programs\RowDelta`
- `%APPDATA%\Microsoft\Windows\Start Menu\Programs\RowDelta.cmd`

## Run the tests

Use Python 3 and Playwright. The test runs the app offline in Chromium and updates preview.png. Set CHROMIUM to override the browser executable.

~~~sh
python -m pip install playwright
python -m playwright install chromium
python test.py
~~~

Tested in Chromium on Linux. Windows setup has not been tested on a Windows machine.

[MIT license](LICENSE) · [vbqu](https://github.com/vbqu)
