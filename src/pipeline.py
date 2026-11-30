"""Command-line entry point for the reproducible pipeline.

Usage (from the project root, with the virtual environment active):

    python -m src.pipeline data      --location satu_mare   # download + aggregate + QC
    python -m src.pipeline tune      --location satu_mare   # development-period model selection
    python -m src.pipeline backtest  --location satu_mare   # rolling-origin test backtest (+ metrics)
    python -m src.pipeline metrics   --location satu_mare   # recompute metrics from saved backtest predictions
    python -m src.pipeline final     --location satu_mare   # train production models on all data
    python -m src.pipeline figures   --location satu_mare   # academic figures + tables
    python -m src.pipeline all       --location satu_mare   # everything above in order
    python -m src.pipeline summary                          # compare all trained locations
    python -m src.pipeline learning  --location satu_mare   # how the models learned (incl. untrained models)
    python -m src.pipeline untrained --location satu_mare   # only: untrained-model forecasts and backtest
"""
from __future__ import annotations

import argparse
import logging
import time


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description="Long-term monthly weather estimation pipeline")
    parser.add_argument("stage", choices=["data", "tune", "backtest", "metrics", "final", "figures", "summary",
                                          "learning", "untrained", "all"])
    parser.add_argument("--location", default="satu_mare")
    parser.add_argument("--force-download", action="store_true")
    parser.add_argument("--skip-lstm", action="store_true", help="Skip the (slower) LSTM model")
    args = parser.parse_args(argv)

    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s",
                        datefmt="%H:%M:%S")
    log = logging.getLogger("pipeline")
    stages = ["data", "tune", "backtest", "final", "figures"] if args.stage == "all" else [args.stage]
    for stage in stages:
        t0 = time.time()
        log.info("=== Stage: %s (%s) ===", stage, args.location)
        if stage == "data":
            from src.preprocessing.dataset import build_monthly_dataset
            build_monthly_dataset(args.location, force_download=args.force_download)
        elif stage == "tune":
            from src.training.tune import run_tuning
            run_tuning(args.location, include_lstm=not args.skip_lstm)
        elif stage == "backtest":
            from src.evaluation.backtest import run_backtest
            run_backtest(args.location, include_lstm=not args.skip_lstm)
        elif stage == "metrics":
            from src.evaluation.backtest import compute_metrics
            compute_metrics(args.location)
        elif stage == "final":
            from src.training.train_final import train_final_models
            train_final_models(args.location, include_lstm=not args.skip_lstm)
        elif stage == "figures":
            from src.visualization.figures import make_all_figures
            make_all_figures(args.location)
        elif stage == "summary":
            from src.evaluation.cross_location import run_cross_location_summary
            run_cross_location_summary()
        elif stage == "learning":
            from src.evaluation.learning_process import run_learning_process
            from src.evaluation.untrained import run_untrained
            from src.visualization.learning_figures import make_learning_figures
            run_untrained(args.location)
            run_learning_process(args.location)
            make_learning_figures(args.location)
        elif stage == "untrained":
            from src.evaluation.untrained import run_untrained
            run_untrained(args.location)
        log.info("=== Stage %s finished in %.1f s ===", stage, time.time() - t0)


if __name__ == "__main__":
    main()
