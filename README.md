# yoConverter

Converts text into binary, except every `1` is a **y** and every `0` is an **o**.
So "Yo!" comes out as `yoyyooy yyoyyyy yooooy`. You can convert it back too.

## What's here

- **`index.html`** — a simple web page. Open it in a browser, type some text,
  and hit Encode (or paste yo-ish and hit Decode).
- **`yoConverter.py`** — the original command-line version. Run it with Python:

  ```
  python yoConverter.py
  ```

  Then type `1` to encode, `0` to decode, or `exit` to quit.

## How it works

Each character is turned into its binary code (`bin(ord(c))`), the groups are
separated by spaces, and then the 1s and 0s are swapped for y's and o's.
Decoding just does the reverse.

## Credits

Original yoConverter program by Emilio.
