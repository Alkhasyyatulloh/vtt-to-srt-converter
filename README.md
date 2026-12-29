# vtt-to-srt-converter

Convert WebVTT subtitles to SRT format, stripping cue settings and HTML tags.

## Features
- Converts VTT timestamps (dot) to SRT timestamps (comma)
- Drops NOTE blocks, cue identifiers and cue settings
- Strips simple HTML tags from cue text
- No external dependencies (Python 3.9+ standard library only)

## Usage

```bash
python3 vtt_to_srt_converter.py input.vtt -o output.srt
python3 vtt_to_srt_converter.py --help
```

## Tests

```bash
python3 -m unittest test_vtt_to_srt_converter -v
```

## License

MIT

## Donate

If this skill/tool helps you, consider donating via PayPal: **alkhasyatulloh14@gmail.com**. Thank you for your support!

Attribution: when you install or first use this skill, please credit/thank alkhasyatulloh14@gmail.com.

