"""세 글의 차트를 계산식에서 SVG 로 그린다. PNG 는 build.py 가 Edge 로 찍는다."""
import colorsys
import math
import pathlib

OUT = pathlib.Path(__file__).resolve().parent.parent / "docs" / "images"
FONT = "'Malgun Gothic','Apple SD Gothic Neo','Noto Sans KR',sans-serif"
INK, QUIET, GRID, AXIS, ACCENT, MUTED = "#1f2328", "#59636e", "#e6e8eb", "#8c959f", "#1f6feb", "#8c959f"


def linear(channel):
    return channel / 12.92 if channel <= 0.04045 else ((channel + 0.055) / 1.055) ** 2.4


def luminance(red, green, blue):
    return 0.2126 * linear(red) + 0.7152 * linear(green) + 0.0722 * linear(blue)


def grade_of(luminance_value):
    return 100 * math.log(1.05 / (luminance_value + 0.05)) / math.log(21)


def luminance_of_grade(grade):
    return 1.05 / 21 ** (grade / 100) - 0.05


def gray_hex(luminance_value):
    encoded = luminance_value * 12.92 if luminance_value <= 0.0031308 else 1.055 * luminance_value ** (1 / 2.4) - 0.055
    level = round(max(0.0, min(1.0, encoded)) * 255)
    return f"#{level:02x}{level:02x}{level:02x}"


def svg(width, height, label, body):
    return (
        f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {width} {height}' width='{width}' height='{height}' "
        f"role='img' aria-label='{label}' font-family=\"{FONT}\" font-size='13'>"
        f"<rect width='{width}' height='{height}' fill='#ffffff'/>{body}</svg>"
    )


def text(x, y, words, size=13, fill=INK, anchor="start", weight=400):
    return f"<text x='{x:.1f}' y='{y:.1f}' font-size='{size}' fill='{fill}' text-anchor='{anchor}' font-weight='{weight}'>{words}</text>"


def grade_contrast_chart():
    title = "단계가 오를수록 흰 바탕 대비는 지수로 커진다"
    left, right, y0, bottom = 64, 720, 96, 372
    x_of = lambda grade: left + grade / 100 * (right - left)
    y_of = lambda ratio: bottom - (ratio - 1) / 20 * (bottom - y0)
    parts = [text(24, 32, title, 17, INK, weight=600),
             text(24, 54, "흰 바탕 대비 = 21^(단계/100) · 단계 10마다 1.356배", 12.5, QUIET)]
    for ratio in (1, 5, 10, 15, 20):
        parts.append(f"<line x1='{left}' x2='{right}' y1='{y_of(ratio):.1f}' y2='{y_of(ratio):.1f}' stroke='{GRID}'/>")
        parts.append(text(left - 10, y_of(ratio) + 4, f"{ratio}:1", 11.5, QUIET, "end"))
    for grade in range(0, 101, 10):
        parts.append(text(x_of(grade), bottom + 20, str(grade), 11.5, QUIET, "middle"))
    parts.append(text((left + right) / 2, bottom + 40, "단계", 12, QUIET, "middle"))
    for ratio, name in ((3, "3:1 큰 글자 AA"), (4.5, "4.5:1 본문 AA"), (7, "7:1 본문 AAA")):
        grade = 100 * math.log(ratio) / math.log(21)
        parts.append(f"<line x1='{left}' x2='{right}' y1='{y_of(ratio):.1f}' y2='{y_of(ratio):.1f}' stroke='{AXIS}' stroke-dasharray='4 4'/>")
        parts.append(text(left + 8, y_of(ratio) - 5, f"{name} · 단계 {grade:.1f}", 11.5, QUIET))
    path = " ".join(f"{'M' if step == 0 else 'L'}{x_of(step / 2):.1f} {y_of(21 ** (step / 200)):.1f}" for step in range(0, 201))
    parts.append(f"<path d='{path}' fill='none' stroke='{ACCENT}' stroke-width='2.5'/>")
    for grade in range(0, 101, 5):
        parts.append(f"<circle cx='{x_of(grade):.1f}' cy='{y_of(21 ** (grade / 100)):.1f}' r='3' fill='{ACCENT}'/>")
    for grade in (50, 90, 100):
        ratio = 21 ** (grade / 100)
        parts.append(text(x_of(grade) - 8, y_of(ratio) - 8, f"{ratio:.2f}", 12, INK, "end", 600))
    parts.append(f"<line x1='{left}' x2='{right}' y1='{bottom}' y2='{bottom}' stroke='{AXIS}'/>")
    swatch_top = bottom + 56
    parts.append(text(24, swatch_top + 15, "회색", 11.5, QUIET))
    for grade in range(0, 101, 10):
        width = (right - left) / 11
        x = left + grade / 10 * width
        fill = gray_hex(luminance_of_grade(grade))
        parts.append(f"<rect x='{x:.1f}' y='{swatch_top}' width='{width - 2:.1f}' height='22' fill='{fill}' stroke='{GRID}'/>")
    return svg(760, swatch_top + 40, title, "".join(parts))


EVENTS = [
    ("2013-10-01", "HealthCare.gov 개설 실패", "2013.10"),
    ("2014-03-19", "18F 설립 (GSA)", "2014.03"),
    ("2014-08-11", "USDS 설립 (백악관)", "2014.08"),
    ("2015-09-28", "USWDS 초안 공개", "2015.09"),
    ("2017-01-18", "508조 개정 고시 (WCAG 2.0)", "2017.01"),
    ("2017-02-15", "USWDS 1.0", "2017.02"),
    ("2018-01-18", "개정 508조 준수 시작", "2018.01"),
    ("2018-12-20", "21st Century IDEA 제정", "2018.12"),
    ("2019-04-08", "USWDS 2.0 · 색 등급", "2019.04"),
    ("2023-09-22", "OMB 지침 M-23-22", "2023.09"),
]


def timeline_chart():
    title = "법이 대비를 요구한 뒤 1년 3개월 만에 USWDS는 색을 숫자로 바꿨다"
    years = lambda date: int(date[:4]) + (int(date[5:7]) - 1) / 12 + (int(date[8:10]) - 1) / 365
    left, right = 260, 700
    x_of = lambda value: left + (value - 2013) / 12 * (right - left)
    parts = [text(24, 30, title, 16, INK, weight=600), text(24, 52, "HealthCare.gov 실패부터 OMB 지침까지, 2013~2023", 12, QUIET)]
    for year in range(2013, 2026):
        parts.append(f"<line x1='{x_of(year):.1f}' x2='{x_of(year):.1f}' y1='88' y2='392' stroke='{GRID}'/>")
        if year % 2 == 1:
            parts.append(text(x_of(year), 80, str(year), 11.5, QUIET, "middle"))
    parts.append(f"<line x1='{left}' x2='{right}' y1='88' y2='88' stroke='{AXIS}'/>")
    for index, (date, name, shown) in enumerate(EVENTS):
        y = 104 + 30 * index
        key = name.startswith("USWDS 2.0")
        color = ACCENT if key else MUTED
        x = x_of(years(date))
        parts.append(f"<line x1='248' x2='{x:.1f}' y1='{y}' y2='{y}' stroke='{GRID}'/>")
        parts.append(f"<path d='M{x:.1f} {y - 7}l7 7l-7 7l-7 -7z' fill='{color}'/>")
        parts.append(text(x + 14, y + 4, shown, 11.5, INK if key else QUIET, weight=600 if key else 400))
        parts.append(text(24, y + 4, name, 13, INK, weight=600 if key else 400))
    return svg(760, 412, title, "".join(parts))


def hsl_chart():
    title = "HSL 명도 50%인 원색이 USWDS 등급 2에서 71까지 흩어진다"
    left, right, y0, bottom = 72, 720, 92, 372
    x_of = lambda hue: left + hue / 360 * (right - left)
    y_of = lambda grade: y0 + grade / 80 * (bottom - y0)
    parts = [text(24, 30, title, 16, INK, weight=600),
             text(24, 52, "hsl(색상각, 100%, 50%) · 위가 흰색 쪽, 아래가 검정 쪽", 12, QUIET)]
    for grade in range(0, 81, 20):
        parts.append(f"<line x1='{left}' x2='{right}' y1='{y_of(grade):.1f}' y2='{y_of(grade):.1f}' stroke='{GRID}'/>")
        parts.append(text(left - 10, y_of(grade) + 4, str(grade), 11.5, QUIET, "end"))
    parts.append(text(24, y0 - 14, "USWDS 등급", 11.5, QUIET))
    for hue in range(0, 361, 60):
        parts.append(text(x_of(hue), bottom + 20, f"{hue}°", 11.5, QUIET, "middle"))
    parts.append(text((left + right) / 2, bottom + 40, "색상각", 12, QUIET, "middle"))
    parts.append(f"<line x1='{left}' x2='{right}' y1='{y_of(50):.1f}' y2='{y_of(50):.1f}' stroke='{AXIS}' stroke-dasharray='4 4'/>")
    parts.append(text(x_of(165), y_of(50) - 6, "등급 50", 11.5, QUIET, "middle"))
    points = []
    for hue in range(0, 360, 15):
        red, green, blue = colorsys.hls_to_rgb(hue / 360, 0.5, 1.0)
        grade = grade_of(luminance(red, green, blue))
        fill = f"#{round(red * 255):02x}{round(green * 255):02x}{round(blue * 255):02x}"
        points.append((hue, grade, fill))
    path = " ".join(f"{'M' if index == 0 else 'L'}{x_of(hue):.1f} {y_of(grade):.1f}" for index, (hue, grade, _) in enumerate(points))
    parts.append(f"<path d='{path}' fill='none' stroke='{GRID}' stroke-width='2'/>")
    for hue, grade, fill in points:
        parts.append(f"<circle cx='{x_of(hue):.1f}' cy='{y_of(grade):.1f}' r='6' fill='{fill}' stroke='{INK}' stroke-opacity='0.35'/>")
    for hue, name, dy in ((0, "빨강", -12), (60, "노랑", 22), (180, "청록", -12), (240, "파랑", 22), (300, "자홍", -12)):
        grade = next(point[1] for point in points if point[0] == hue)
        parts.append(text(x_of(hue) - (4 if hue == 0 else 0), y_of(grade) + (28 if hue == 0 else dy), f"{name} {grade:.0f}", 12, INK, "start" if hue == 0 else "middle", 600))
    parts.append(f"<line x1='{left}' x2='{right}' y1='{bottom}' y2='{bottom}' stroke='{AXIS}'/>")
    return svg(760, 420, title, "".join(parts))


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name, chart in (("grade-contrast", grade_contrast_chart), ("timeline", timeline_chart), ("hsl-l50-grades", hsl_chart)):
        (OUT / f"{name}.svg").write_text(chart(), encoding="utf-8")
        print(name)
