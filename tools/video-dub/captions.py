"""Timeline interchange and subtitle serialization. All times are absolute seconds."""

import html
import json
import re
import unicodedata


def save(path, obj):
    path.write_text(
        json.dumps(obj, ensure_ascii=False, indent=2, allow_nan=False) + "\n", encoding="utf8"
    )


def validate(rows, duration):
    if not isinstance(rows, list) or not rows:
        raise ValueError("未发现可配音语句。纯音乐或无声视频请使用 --script 指定讲稿。")
    for i, row in enumerate(rows, 1):
        start, end = float(row["start"]), float(row["end"])
        text = row["text"].strip()
        if not (0 <= start < end <= duration + 0.001 and end - start >= 0.0999 and text):
            raise ValueError(f"第 {i} 句为空、过短或超出视频：{start}–{end}")
        row.update(
            start=round(start, 3),
            end=round(min(duration, end), 3),
            text=text,
            speaker=str(row.get("speaker", "S1")),
        )
        if not row["speaker"].strip() or "\n" in row["speaker"]:
            raise ValueError("说话人标识不能为空或跨行。")
    return sorted(rows, key=lambda r: r["start"])


def read_script(path):
    data = path.read_text(encoding="utf-8-sig")
    if path.suffix.lower() == ".json":
        return json.loads(data)

    def parse(s):
        h, m, sec = s.replace(",", ".").split(":")
        return int(h) * 3600 + int(m) * 60 + float(sec)

    result = []
    for block in re.split(r"\n\s*\n", data.strip()):
        lines = block.splitlines()
        if lines and lines[0].isdigit():
            lines.pop(0)
        start, end = lines[0].split("-->")
        result.append(
            {
                "start": parse(start.strip()),
                "end": parse(end.strip()),
                "text": html.unescape(" ".join(lines[1:])),
            }
        )
    return result


def ts(t, kind):
    unit = 100 if kind == "ass" else 1000
    seconds, sub = divmod(round(t * unit), unit)
    minutes, sec = divmod(seconds, 60)
    hour, minute = divmod(minutes, 60)
    if kind == "ass":
        return f"{hour}:{minute:02}:{sec:02}.{sub:02}"
    sep = "," if kind == "srt" else "."
    return f"{hour:02}:{minute:02}:{sec:02}{sep}{sub:03}"


def wrap(text, width):
    lines, line, count = [], "", 0
    for part in re.findall(r"[a-zA-Z0-9_]+|.", text.replace("\n", " ")):
        size = sum(2 if unicodedata.east_asian_width(c) in ("W", "F") else 1 for c in part)
        if line and count + size > width and part not in "，。？！；：,.?!":
            lines.append(line.strip())
            line = ""
            count = 0
        line += part
        count += size
    return "\n".join(lines + [line.strip()])


def write(rows, folder, args):
    if not re.fullmatch("[0-9a-fA-F]{6}", args.color) or re.search(r"[,\r\n]", args.font):
        raise ValueError("字幕颜色用 RRGGBB；字体名不能包含逗号或换行。")
    color = "".join(args.color[i : i + 2] for i in (4, 2, 0))
    ass = [
        "[Script Info]",
        "ScriptType: v4.00+",
        "PlayResX: 1920",
        "PlayResY: 1080",
        "ScaledBorderAndShadow: yes",
        "",
        "[V4+ Styles]",
        "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
        f"Style: Default,{args.font},{args.size},&H00{color},&H00FFFFFF,&H00181818,&H65000000,-1,0,0,0,100,100,0,0,1,3,1,{args.position},64,64,66,1",
        "",
        "[Events]",
        "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text",
    ]
    srt, vtt = [], ["WEBVTT\n"]
    for i, r in enumerate(rows, 1):
        s, e = r["start"], r["end"]
        label = f"{r['speaker']}：" if args.labels else ""
        text = wrap(label + r["text"], args.width)
        for kind, lines in [("srt", srt), ("vtt", vtt)]:
            lines.append(f"{i}\n{ts(s, kind)} --> {ts(e, kind)}\n{html.escape(text, quote=False)}\n")
        safe = text.translate(str.maketrans({"{": "｛", "}": "｝", "\\": "＼"})).replace("\n", r"\N")
        ass.append(f"Dialogue: 0,{ts(s, 'ass')},{ts(e, 'ass')},Default,,0,0,0,,{safe}")
    for kind, lines in [("srt", srt), ("vtt", vtt), ("ass", ass)]:
        (folder / f"captions.{kind}").write_text("\n".join(lines) + "\n", encoding="utf8")
