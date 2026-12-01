#!/usr/bin/env python3
"""
Сборка аниматика «Это всё моё родное».

Вход:  animatic/raw/s01..s08.png  — готовые кадры (16:9)
       (остальные планы — раскадровочные карты, рисуются здесь же)
Выход: animatic/out/animatic_16x9.mp4  — 1920x1080, 24 fps, H.264
       animatic/out/animatic_16x9_silent.mp4
       animatic/out/lyrics.ass
"""
import os
import subprocess
import textwrap
from pathlib import Path

import imageio_ffmpeg
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance

ROOT = Path(__file__).resolve().parent
RAW = ROOT / "raw"
CARDS = ROOT / "cards"
OUT = ROOT / "out"
for d in (CARDS, OUT):
    d.mkdir(parents=True, exist_ok=True)

FF = imageio_ffmpeg.get_ffmpeg_exe()
W, H = 1920, 1080
FPS = 24

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

# ----------------------------------------------------------------------------
# Монтажный план: (код, длительность, строка песни, план/оптика, движение камеры,
# фоновый кадр для карты, тип Ken Burns)
# kb: ("in"|"out"|"pan_l"|"pan_r"|"tilt_up"|"still", старт_зум, конец_зум)
# ----------------------------------------------------------------------------
SHOTS = [
    dict(code="S01", dur=11.0, line="Золотые маковки церквей над рекою",
         plan="Общий · 35 мм · рассвет, туман", move="Медленный полёт вперёд над водой к церкви",
         bg="s01", kb=("in", 1.00, 1.10)),
    dict(code="S02", dur=9.0, line="Земляника спелая с парным молоком",
         plan="Макро · 100 мм · контровой свет", move="Молоко льётся, чашка и свет чуть плывут",
         bg="s02", kb=("in", 1.02, 1.12)),
    dict(code="S03", dur=9.0, line="Я бегу по скошенной траве",
         plan="Общий · 35 мм · высота ребёнка", move="Камера пятится, мальчик бежит на объектив",
         bg="s03", kb=("in", 1.04, 1.14)),
    dict(code="S04", dur=9.0, line="Небо голубое высоко…",
         plan="Верхний ракурс · 35 мм", move="Медленный тилт вверх, от лица к небу",
         bg="s04", kb=("tilt_up", 1.00, 1.08)),
    dict(code="S05", dur=9.0, line="Я ещё мальчишка лет пяти",
         plan="Крупный портрет · 85 мм f/1.8", move="Микро-мимика, почти статичная камера",
         bg="s05", kb=("in", 1.00, 1.05)),
    dict(code="S06", dur=9.0, line="Бабушкины сказки про любовь и отвагу",
         plan="Средний двусторонний · 50 мм", move="Лёгкий проезд вправо, лампа мерцает",
         bg="s06", kb=("pan_r", 1.04, 1.04)),
    dict(code="S07", dur=9.0, line="Дедовы медали «За Берлин» и «За Прагу»",
         plan="Макро · 100 мм · утренний свет", move="Большой палец трёт медаль, пыль в луче",
         bg="s07", kb=("in", 1.02, 1.10)),
    dict(code="S08", dur=9.0, line="И весенний праздничный салют…",
         plan="Общий · 35 мм · ночь", move="Салют, дым идёт вправо, отражения в воде",
         bg="s08", kb=("tilt_up", 1.02, 1.10)),
    dict(code="S09", dur=10.0, line="Знаю, что все вместе мы — народ!",
         plan="Общий · 35 мм · сумерки, длинный стол", move="Проезд вдоль стола вправо, гирлянда качается",
         bg="s06", kb=("pan_r", 1.03, 1.03)),
    dict(code="S10", dur=16.0, line="Это всё моё родное",
         plan="Рельсовый проезд · 50 мм · золотой час", move="Трекинг вдоль берега, мальчик бежит слева направо",
         bg="s01", kb=("pan_r", 1.06, 1.06)),
    dict(code="S11", dur=12.0, line="Время равнодушное пройдёт по округе",
         plan="Общий · 35 мм · пасмурно, после дождя", move="Медленный наезд со спины, шаг в шаг",
         bg="s01", kb=("in", 1.00, 1.08)),
    dict(code="S12", dur=10.0, line="Вычеркнув родные для меня адреса",
         plan="Средний · 50 мм · плоский свет", move="Камера медленно идёт к дому, не к человеку",
         bg="s06", kb=("in", 1.02, 1.09)),
    dict(code="S13", dur=10.0, line="Мы познаем прибыль и расчёт",
         plan="Средний · 35 мм · офисный свет", move="Ручка скользит по бумагам, лёгкий проезд",
         bg="s02", kb=("pan_l", 1.05, 1.05)),
    dict(code="S14", dur=9.0, line="Но друг в друге перестанем видеть небеса…",
         plan="Нижний ракурс · 35 мм · толпа", move="Толпа идёт, один стоящий поднимает голову",
         bg="s08", kb=("still", 1.06, 1.06)),
    dict(code="S15", dur=12.0, line="И когда мне станет тяжело",
         plan="Крупный · 50 мм f/1.4 · ночь, одно окно", move="Только дыхание и дождь по стеклу",
         bg="s08", kb=("in", 1.00, 1.04)),
    dict(code="S16", dur=11.0, line="Я снова скажу себе, всем временам назло…",
         plan="Общий · 50 мм · рассвет, туман", move="Камера идёт за человеком к церкви",
         bg="s01", kb=("in", 1.02, 1.10)),
    dict(code="S17", dur=12.0, line="Это то, что не купить и не отнять…",
         plan="Финальный общий · 50 мм · закат", move="Медленный наезд, свет гаснет на полступени",
         bg="s01", kb=("in", 1.00, 1.06)),
]

HAVE_FRAMES = {f.stem.lower() for f in RAW.glob("s*.png")}


# ----------------------------------------------------------------------------
# Раскадровочная карта для ещё не сгенерированных планов
# ----------------------------------------------------------------------------
def make_card(shot):
    """Фон — размытый затемнённый кадр из той же сцены, поверх — данные плана."""
    bg_path = RAW / f"{shot['bg'].lower()}.png"
    bg = Image.open(bg_path).convert("RGB")

    # кроп в 16:9
    bw, bh = bg.size
    target = W / H
    if bw / bh > target:
        nw = int(bh * target)
        bg = bg.crop(((bw - nw) // 2, 0, (bw + nw) // 2, bh))
    else:
        nh = int(bw / target)
        bg = bg.crop((0, (bh - nh) // 2, bw, (bh + nh) // 2))
    bg = bg.resize((W, H), Image.LANCZOS)
    # автокоррекция яркости подложки: тёмные исходники не должны стать чёрными
    from PIL import ImageStat
    mean_lum = ImageStat.Stat(bg.convert("L")).mean[0]
    boost = 1.0
    if mean_lum < 95:
        boost = min(2.6, (95.0 / max(mean_lum, 8)) ** 0.85)
    bg = ImageEnhance.Brightness(bg).enhance(boost)
    bg = bg.filter(ImageFilter.GaussianBlur(22))
    bg = ImageEnhance.Color(bg).enhance(0.55)
    bg = ImageEnhance.Brightness(bg).enhance(0.68)

    # тёплая подложка
    tint = Image.new("RGB", (W, H), (26, 22, 18))
    bg = Image.blend(bg, tint, 0.28)

    # градиент: слева тёмная плашка под текст, справа — кадр читается
    grad_img = Image.new("L", (W, H), 0)
    gd = ImageDraw.Draw(grad_img)
    for x in range(W):
        gd.line([(x, 0), (x, H)], fill=int(215 * max(0.0, 1 - x / (W * 0.66)) ** 0.8))
    for y in range(H):
        v = int(90 * max(0.0, (y - H * 0.55) / (H * 0.45)) ** 1.5)
        if v:
            gd.line([(0, y), (W, y)], fill=v)
    black = Image.new("RGB", (W, H), (9, 8, 7))
    bg = Image.composite(black, bg, grad_img)

    d = ImageDraw.Draw(bg, "RGBA")

    # рамка кадра + сетка третей
    m = 58
    d.rectangle([m, m, W - m, H - m], outline=(220, 210, 195, 42), width=2)
    for i in (1, 2):
        x = m + (W - 2 * m) * i / 3
        y = m + (H - 2 * m) * i / 3
        d.line([(x, m), (x, H - m)], fill=(220, 210, 195, 16), width=1)
        d.line([(m, y), (W - m, y)], fill=(220, 210, 195, 16), width=1)

    # метки углов
    cl = 34
    for cx, cy, dx, dy in ((m, m, 1, 1), (W - m, m, -1, 1), (m, H - m, 1, -1), (W - m, H - m, -1, -1)):
        d.line([(cx, cy), (cx + cl * dx, cy)], fill=(230, 220, 205, 120), width=2)
        d.line([(cx, cy), (cx, cy + cl * dy)], fill=(230, 220, 205, 120), width=2)

    f_tag = ImageFont.truetype(SANS_B, 22)
    f_num = ImageFont.truetype(SERIF_B, 92)
    f_line = ImageFont.truetype(SERIF, 52)
    f_meta = ImageFont.truetype(SANS, 27)
    f_meta_b = ImageFont.truetype(SANS_B, 24)

    # шапка
    d.text((m + 34, m + 30), "РАСКАДРОВКА · КАДР В ГЕНЕРАЦИИ", font=f_tag,
           fill=(232, 222, 205, 150))

    # номер плана
    d.text((m + 32, 236), shot["code"], font=f_num, fill=(240, 232, 218, 235))
    num_w = d.textlength(shot["code"], font=f_num)
    d.line([(m + 36 + num_w + 26, 262), (m + 36 + num_w + 130, 262)],
           fill=(214, 158, 96, 200), width=3)

    # строка песни
    line = shot["line"]
    while d.textlength(line, font=f_line) > W - 2 * m - 96 and len(line) > 10:
        f_line = ImageFont.truetype(SERIF, f_line.size - 3)
    d.text((m + 34, 352), line, font=f_line, fill=(250, 244, 232, 250),
           stroke_width=1, stroke_fill=(0, 0, 0, 90))

    # мета
    y = 470
    d.text((m + 36, y), "ПЛАН", font=f_meta_b, fill=(214, 158, 96, 220))
    d.text((m + 36, y + 34), shot["plan"], font=f_meta, fill=(228, 220, 206, 215))
    y += 100
    d.text((m + 36, y), "ДВИЖЕНИЕ", font=f_meta_b, fill=(214, 158, 96, 220))
    wrapped = textwrap.fill(shot["move"], width=62)
    d.multiline_text((m + 36, y + 34), wrapped, font=f_meta,
                     fill=(228, 220, 206, 215), spacing=10)

    # подпись внизу
    f_foot = ImageFont.truetype(SANS, 21)
    d.text((m + 34, H - m - 52),
           "Animatic · промт-пак «Это всё моё родное» · 16:9 · финальный кадр будет сгенерирован по 02-shots.md",
           font=f_foot, fill=(200, 192, 178, 120))

    path = CARDS / f"{shot['code']}.png"
    bg.save(path)
    return path


# ----------------------------------------------------------------------------
# Заголовок и финальная карточка
# ----------------------------------------------------------------------------
def make_title():
    img = Image.new("RGB", (W, H), (10, 9, 8))
    d = ImageDraw.Draw(img)
    for y in range(H):
        v = int(14 * (1 - abs(y - H / 2) / (H / 2)))
        d.line([(0, y), (W, y)], fill=(10 + v, 9 + v, 8 + int(v * 0.9)))
    f1 = ImageFont.truetype(SERIF, 74)
    f2 = ImageFont.truetype(SANS, 25)
    t1 = "Это всё моё родное"
    t2 = "АН ИМАТИК · РЕАЛИСТИЧНЫЙ КЛИП · 16:9 · 2:45"
    d.text(((W - d.textlength(t1, font=f1)) / 2, H / 2 - 90), t1, font=f1, fill=(238, 230, 216))
    d.text(((W - d.textlength(t2, font=f2)) / 2, H / 2 + 20), t2, font=f2, fill=(150, 140, 126))
    p = OUT / "title.png"
    img.save(p)
    return p


def make_end():
    # тонированный фон вместо плоской заливки: мягкий вертикальный градиент
    img = Image.new("RGB", (W, H), (12, 11, 10))
    d = ImageDraw.Draw(img)
    for y in range(H):
        k = 1.0 - abs((y / H) - 0.5) * 2.0
        v = int(9 * k ** 2)
        d.line([(0, y), (W, y)], fill=(12 + v, 11 + v, 10 + int(v * 0.9)))

    # едва заметная рамка-кадр
    m = 58
    d.rectangle([m, m, W - m, H - m], outline=(180, 168, 148, 30), width=1)

    f1 = ImageFont.truetype(SERIF, 44)
    f2 = ImageFont.truetype(SANS, 20)
    f3 = ImageFont.truetype(SANS, 18)
    t1 = "Это то, что не купить и не отнять"
    t2 = "8 из 17 планов оживлены движением камеры · остальные — раскадровочные карты"
    t3 = "Промт-пак: video-prompts/ · сборка: animatic/build.py"
    d.text(((W - d.textlength(t1, font=f1)) / 2, H / 2 - 60), t1, font=f1, fill=(214, 204, 186))
    d.text(((W - d.textlength(t2, font=f2)) / 2, H / 2 + 26), t2, font=f2, fill=(124, 116, 106))
    d.text(((W - d.textlength(t3, font=f3)) / 2, H / 2 + 64), t3, font=f3, fill=(86, 80, 74))
    p = OUT / "end.png"
    img.save(p)
    return p


# ----------------------------------------------------------------------------
# Видео: Ken Burns на готовых кадрах, статика на картах
# ----------------------------------------------------------------------------
def upscale_filter():
    return (
        f"scale={W * 2}:{H * 2}:force_original_aspect_ratio=increase:flags=lanczos,"
        f"crop={W * 2}:{H * 2},setsar=1"
    )


def zoom_expr(z0, z1, n):
    return f"'{z0}+({z1}-{z0})*on/{max(n - 1, 1)}'"


def build_clip(shot, src, idx):
    dur = shot["dur"]
    n = int(round(dur * FPS))
    kb, z0, z1 = shot["kb"]
    zexpr = zoom_expr(z0, z1, n)

    is_card = shot["code"].lower() not in HAVE_FRAMES

    if is_card:
        # карты — статичные кадры, без zoompan (иначе дрожат субпиксели текста)
        vf = (
            f"{upscale_filter()},fps={FPS},format=yuv420p"
            f"{f',fade=t=in:st=0:d=1.2' if idx == 0 else ''}"
            f",fade=t=out:st={dur - 0.35:.2f}:d=0.35"
        )
        out = OUT / f"clip_{shot['code']}.mp4"
        subprocess.run(
            [FF, "-y", "-loop", "1", "-t", f"{dur:.2f}", "-i", str(src),
             "-vf", vf, "-c:v", "libx264", "-preset", "medium", "-crf", "18",
             "-pix_fmt", "yuv420p", "-r", str(FPS), "-t", f"{dur:.2f}", str(out)],
            check=True, capture_output=True)
        return out

    if kb == "in":
        x = "iw/2-(iw/zoom)/2"
        y = "ih/2-(ih/zoom)/2"
    elif kb == "pan_r":
        x = f"(iw-iw/zoom)*(on/{max(n - 1, 1)})"
        y = "ih/2-(ih/zoom)/2"
    elif kb == "pan_l":
        x = f"(iw-iw/zoom)*(1-on/{max(n - 1, 1)})"
        y = "ih/2-(ih/zoom)/2"
    elif kb == "tilt_up":
        x = "iw/2-(iw/zoom)/2"
        y = f"(ih-ih/zoom)*(1-on/{max(n - 1, 1)}*0.55)"
    else:  # still
        zexpr = f"'{z0}'"
        x = "iw/2-(iw/zoom)/2"
        y = "ih/2-(ih/zoom)/2"

    fade = ""
    if idx == 0:
        fade = f",fade=t=in:st=0:d=1.2"
    fade += f",fade=t=out:st={dur - 0.35:.2f}:d=0.35"

    vf = (
        f"{upscale_filter()},"
        f"zoompan=z={zexpr}:x={x}:y={y}:d=1:s={W}x{H}:fps={FPS},"
        f"format=yuv420p{fade}"
    )

    out = OUT / f"clip_{shot['code']}.mp4"
    cmd = [
        FF, "-y", "-loop", "1", "-t", f"{dur:.2f}", "-i", str(src),
        "-vf", vf,
        "-c:v", "libx264", "-preset", "medium", "-crf", "18",
        "-pix_fmt", "yuv420p", "-r", str(FPS), "-t", f"{dur:.2f}",
        str(out),
    ]
    subprocess.run(cmd, check=True, capture_output=True)
    return out



def ass_time(t):
    h = int(t // 3600); m = int((t % 3600) // 60); sec = t % 60
    return f"{h:d}:{m:02d}:{sec:05.2f}"


def make_subs(start_offsets):
    """Строки песни — только на сгенерированных кадрах, на картах текст уже есть."""
    header = """[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Lyric,DejaVu Serif,46,&H00F2E8D6,&H000000FF,&H64000000,&H8C000000,0,0,0,0,100,100,1,0,1,0,0,2,120,120,140,204

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    ev = []
    for shot in SHOTS:
        if shot["code"].lower() not in HAVE_FRAMES:
            continue
        st = start_offsets[shot["code"]]
        en = st + shot["dur"] - 1.0
        txt = shot["line"]
        ev.append(f"Dialogue: 0,{ass_time(st)},{ass_time(en)},Lyric,,0,0,0,,{{\fad(700,700)}}{txt}")
    path = OUT / "lyrics.ass"
    path.write_text(header + "\n".join(ev) + "\n", encoding="utf-8")
    return path


def main():
    make_title()
    make_end()

    clips = []
    for i, shot in enumerate(SHOTS):
        src = RAW / f"{shot['code'].lower()}.png"
        if shot["code"].lower() not in HAVE_FRAMES:
            src = make_card(shot)
        expected = OUT / f"clip_{shot['code']}.mp4"
        # переиспользуем уже собранный клип, если он есть и свежий
        if expected.exists() and expected.stat().st_mtime > src.stat().st_mtime:
            clips.append(expected)
        else:
            clips.append(build_clip(shot, src, i))
        print(f"  clip {shot['code']}  {shot['dur']}s  "
              f"{'frame' if shot['code'].lower() in HAVE_FRAMES else 'card'}")

    # склейка с мягкими переходами
    trans = 0.6
    title_d, end_d = 4.5, 4.5

    inputs = []
    for c in clips:
        inputs += ["-i", str(c)]
    title_idx = len(clips)
    inputs += ["-loop", "1", "-t", f"{title_d}", "-i", str(OUT / "title.png")]
    end_idx = len(clips) + 1
    inputs += ["-loop", "1", "-t", f"{end_d}", "-i", str(OUT / "end.png")]

    # порядок входа -> его длительность
    order = [(title_idx, title_d)] + [(i, s["dur"]) for i, s in enumerate(SHOTS)] + [(end_idx, end_d)]

    fc = []
    for k, (src_idx, d) in enumerate(order):
        fc.append(
            f"[{src_idx}:v]scale={W}:{H}:force_original_aspect_ratio=increase,"
            f"crop={W}:{H},setsar=1,fps={FPS},format=yuv420p,"
            f"settb=AVTB,trim=duration={d:.3f},setpts=PTS-STARTPTS[v{k}]"
        )

    # offset для xfade = суммарная длина уже склеенного минус переход
    cur = "v0"
    acc = order[0][1]
    for k in range(1, len(order)):
        offset = acc - trans
        outl = f"x{k}"
        fc.append(
            f"[{cur}][v{k}]xfade=transition=fade:duration={trans}:offset={offset:.3f}[{outl}]"
        )
        acc = acc + order[k][1] - trans
        cur = outl

    # сквозные тайминги -> субтитры строк на сгенерированных кадрах
    starts, t0 = {}, title_d - trans
    for sh in SHOTS:
        starts[sh["code"]] = t0
        t0 += sh["dur"] - trans
    ass = make_subs(starts)

    fc.append(f"[{cur}]ass={ass},format=yuv420p[vout]")

    silent = OUT / "animatic_16x9_silent.mp4"
    total = acc

    cmd = [FF, "-y", *inputs, "-filter_complex", ";".join(fc), "-map", "[vout]",
           "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
           "-pix_fmt", "yuv420p", "-r", str(FPS), "-t", f"{total:.2f}", str(silent)]
    subprocess.run(cmd, check=True, capture_output=True)

    # тихая атмосферная подкладка (плейсхолдер вместо песни)
    amb = OUT / "ambience.m4a"
    acmd = [
        FF, "-y",
        "-f", "lavfi", "-i", f"sine=frequency=55:duration={total:.2f}",
        "-f", "lavfi", "-i", f"sine=frequency=82.41:duration={total:.2f}",
        "-f", "lavfi", "-i", f"sine=frequency=110:duration={total:.2f}",
        "-f", "lavfi", "-i", f"anoisesrc=d={total:.2f}:c=brown:a=0.35:r=48000",
        "-filter_complex",
        "[0:a]volume=0.10,tremolo=f=0.11:d=0.4[a0];"
        "[1:a]volume=0.055,tremolo=f=0.13:d=0.5[a1];"
        "[2:a]volume=0.03[a2];"
        "[3:a]lowpass=f=520,highpass=f=70,volume=0.10[a3];"
        "[a0][a1][a2][a3]amix=inputs=4:normalize=0,"
        f"afade=t=in:st=0:d=6,afade=t=out:st={total - 8:.2f}:d=8,volume=2.2,
        "alimiter=limit=0.5[out]",
        "-map", "[out]", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
        str(amb),
    ]
    subprocess.run(acmd, check=True, capture_output=True)

    final = OUT / "animatic_16x9.mp4"
    mux = [
        FF, "-y", "-i", str(silent), "-i", str(amb),
        "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", str(final),
    ]
    subprocess.run(mux, check=True, capture_output=True)

    print(f"\ngotovo: {final}  ({total:.1f}s)")
    return final


if __name__ == "__main__":
    main()
