#!/usr/bin/env python3

import config
from analytics import Research


def build_report(
    total: int,
    heads: int,
    tails: int,
    heads_fraction: float,
    tails_fraction: float,
    predictions: list[list[int]],
) -> str:
    pred_heads = sum(row[0] for row in predictions)
    pred_tails = sum(row[1] for row in predictions)

    return config.REPORT_TEMPLATE.format(
        num_of_obs=total,
        num_of_heads=heads,
        num_of_tails=tails,
        heads_pct=f"{heads_fraction * 100:.2f}",
        tails_pct=f"{tails_fraction * 100:.2f}",
        steps=config.NUM_OF_STEPS,
        pred_heads=pred_heads,
        pred_tails=pred_tails,
    )


def main() -> None:
    research = Research(config.DATA_FILE)

    data = research.file_reader()

    analytics = Research.Analytics(data)

    heads, tails = analytics.counts()
    heads_fraction, tails_fraction = analytics.fractions(heads, tails)
    predictions = analytics.predict_random(config.NUM_OF_STEPS)

    report = build_report(
        total=heads + tails,
        heads=heads,
        tails=tails,
        heads_fraction=heads_fraction,
        tails_fraction=tails_fraction,
        predictions=predictions,
    )

    analytics.save_file(report, config.REPORT_FILE)

    print(f"Report successfully created: {config.REPORT_FILE}")


if __name__ == "__main__":
    main()
