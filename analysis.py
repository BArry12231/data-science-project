import csv
import json
import statistics
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data" / "iris.csv"
VISUALS = ROOT / "visualizations"
COLORS = {
    "setosa": "#1d9e89",
    "versicolor": "#e29b35",
    "virginica": "#7357b5",
}
LABELS = {
    "setosa": "Setosa",
    "versicolor": "Versicolor",
    "virginica": "Virginica",
}


def font(size, bold=False):
    names = ["arialbd.ttf", "DejaVuSans-Bold.ttf"] if bold else ["arial.ttf", "DejaVuSans.ttf"]
    for name in names:
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            pass
    return ImageFont.load_default()


def load_data():
    with DATA.open(newline="", encoding="utf-8") as source:
        rows = list(csv.DictReader(source))
    observations = []
    for row in rows:
        observations.append(
            {
                "species": row["species"].removeprefix("Iris-").lower(),
                "sepal_length": float(row["sepal_length_cm"]),
                "sepal_width": float(row["sepal_width_cm"]),
                "petal_length": float(row["petal_length_cm"]),
                "petal_width": float(row["petal_width_cm"]),
            }
        )
    return observations


def summary(observations):
    result = {}
    for species in COLORS:
        subset = [row for row in observations if row["species"] == species]
        lengths = [row["petal_length"] for row in subset]
        widths = [row["petal_width"] for row in subset]
        quartiles = statistics.quantiles(lengths, n=4, method="inclusive")
        result[species] = {
            "count": len(subset),
            "mean_petal_length_cm": round(statistics.mean(lengths), 3),
            "mean_petal_width_cm": round(statistics.mean(widths), 3),
            "min_petal_length_cm": min(lengths),
            "q1_petal_length_cm": round(quartiles[0], 3),
            "median_petal_length_cm": statistics.median(lengths),
            "q3_petal_length_cm": round(quartiles[2], 3),
            "max_petal_length_cm": max(lengths),
        }
    return result


def base_image(title, subtitle):
    image = Image.new("RGB", (1200, 720), "#fbfcfe")
    draw = ImageDraw.Draw(image)
    draw.text((72, 47), title, fill="#15213a", font=font(37, True))
    draw.text((73, 101), subtitle, fill="#5d6b80", font=font(19))
    draw.line((72, 145, 1128, 145), fill="#dfe5ec", width=2)
    draw.text((73, 677), "Source: UCI Machine Learning Repository · Iris · CC BY 4.0", fill="#718096", font=font(15))
    return image, draw


def scatter_plot(observations):
    image, draw = base_image(
        "Petal dimensions by iris species",
        "Each point represents one flower. The two petal measurements are in centimetres.",
    )
    left, top, right, bottom = 125, 205, 930, 592

    def x_position(value):
        return left + (value - 0.5) / 6.5 * (right - left)

    def y_position(value):
        return bottom - value / 2.6 * (bottom - top)

    for tick in range(1, 8):
        x = x_position(tick)
        draw.line((x, top, x, bottom), fill="#e7ebf0", width=1)
        draw.text((x - 6, bottom + 14), str(tick), fill="#526176", font=font(17))
    for tick in (0, 0.5, 1, 1.5, 2, 2.5):
        y = y_position(tick)
        draw.line((left, y, right, y), fill="#e7ebf0", width=1)
        draw.text((72, y - 11), f"{tick:g}", fill="#526176", font=font(17))
    draw.line((left, bottom, right, bottom), fill="#8b99aa", width=2)
    draw.line((left, top, left, bottom), fill="#8b99aa", width=2)
    draw.text((440, 630), "Petal length (cm)", fill="#27364d", font=font(19, True))
    draw.text((72, 170), "Petal width (cm)", fill="#27364d", font=font(19, True))

    points = Image.new("RGBA", image.size, (0, 0, 0, 0))
    point_draw = ImageDraw.Draw(points)
    for row in observations:
        x = x_position(row["petal_length"])
        y = y_position(row["petal_width"])
        point_draw.ellipse((x - 6, y - 6, x + 6, y + 6), fill=COLORS[row["species"]] + "b8", outline="white", width=1)
    image = Image.alpha_composite(image.convert("RGBA"), points).convert("RGB")
    draw = ImageDraw.Draw(image)
    draw.text((975, 235), "Species", fill="#27364d", font=font(20, True))
    for index, species in enumerate(COLORS):
        y = 284 + 48 * index
        draw.ellipse((977, y, 995, y + 18), fill=COLORS[species])
        draw.text((1008, y - 4), LABELS[species], fill="#27364d", font=font(17))
    image.save(VISUALS / "petal_scatter.png")


def box_plot(stats):
    image, draw = base_image(
        "How petal length varies",
        "Boxes show the middle 50% of observations; the line inside each box is the median.",
    )
    left, top, right, bottom = 245, 210, 1080, 585

    def x_position(value):
        return left + value / 7 * (right - left)

    for tick in range(8):
        x = x_position(tick)
        draw.line((x, top, x, bottom), fill="#e7ebf0", width=1)
        draw.text((x - 6, bottom + 14), str(tick), fill="#526176", font=font(17))
    draw.line((left, bottom, right, bottom), fill="#8b99aa", width=2)
    draw.text((580, 630), "Petal length (cm)", fill="#27364d", font=font(19, True))

    for index, species in enumerate(COLORS):
        y = 270 + index * 125
        values = stats[species]
        low = x_position(values["min_petal_length_cm"])
        q1 = x_position(values["q1_petal_length_cm"])
        median = x_position(values["median_petal_length_cm"])
        q3 = x_position(values["q3_petal_length_cm"])
        high = x_position(values["max_petal_length_cm"])
        draw.text((71, y - 14), LABELS[species], fill="#27364d", font=font(20, True))
        draw.line((low, y, high, y), fill=COLORS[species], width=4)
        draw.line((low, y - 14, low, y + 14), fill=COLORS[species], width=4)
        draw.line((high, y - 14, high, y + 14), fill=COLORS[species], width=4)
        draw.rounded_rectangle((q1, y - 28, q3, y + 28), radius=6, fill=COLORS[species], outline="#ffffff", width=2)
        draw.line((median, y - 28, median, y + 28), fill="#ffffff", width=5)
        draw.text((high + 14, y - 13), f"{values['median_petal_length_cm']:.2f} median", fill="#526176", font=font(16))
    image.save(VISUALS / "petal_length_boxplot.png")


def main():
    VISUALS.mkdir(exist_ok=True)
    observations = load_data()
    stats = summary(observations)
    scatter_plot(observations)
    box_plot(stats)
    (ROOT / "results.json").write_text(json.dumps(stats, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(stats, indent=2))


if __name__ == "__main__":
    main()
