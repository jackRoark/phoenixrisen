from __future__ import annotations

import csv
import json
import re
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Iterable


INCREMENTAL_RE = re.compile(r'"type"\s*:\s*"incremental"')
TS_RE = re.compile(r"\[(?P<ts>[\d\-:\.\+ ]+)\]")


def extract_incremental_json_lines(
    path: Path,
    start_utc: datetime,
    end_utc: datetime,
) -> Iterable[dict[str, Any]]:
    if start_utc.tzinfo is None or end_utc.tzinfo is None:
        raise ValueError("start_utc and end_utc must be timezone-aware (UTC)")
    if start_utc >= end_utc:
        raise ValueError("start_utc must be < end_utc")

    with path.open("r", encoding="utf-8") as f:
        for line in f:
            if not INCREMENTAL_RE.search(line):
                continue

            ts_match = TS_RE.search(line)
            if not ts_match:
                continue

            try:
                line_ts = datetime.fromisoformat(
                    ts_match["ts"]
                ).astimezone(timezone.utc)
            except ValueError:
                continue

            if not (start_utc <= line_ts < end_utc):
                continue

            try:
                payload_start = line.index("]") + 1
                payload = line[payload_start:].strip()
                yield json.loads(payload)
            except (ValueError, json.JSONDecodeError):
                continue


def iter_orders(
    records: Iterable[dict[str, Any]],
) -> Iterable[tuple[str, str, str, int]]:
    for record in records:
        try:
            sequence = record["sequence"]
        except KeyError:
            continue

        orders = record.get("orders_p")
        if not isinstance(orders, list):
            continue

        for order in orders:
            try:
                yield (
                    order["actionTimeNs"],
                    order["transactTimeNs"],
                    order["action"],
                    order["actionBy"],
                    order["symbol"],
                    order["side"],
                    order["posSide"],
                    order["ordType"],
                    order["ordStatus"],
                    order["execStatus"],
                    order["clOrdID"],
                    order["orderQty"],
                    order["curPosSize"],
                    order["execQty"],
                    order["closedSize"],
                    order["cumQty"],
                    order["stopLossRp"],
                    order["stopPxRp"],
                    order["priceRp"],
                    order["execPriceRp"],
                    order["feeRateRr"],
                    sequence,
                )

            except KeyError:
                continue



def write_csv(rows: Iterable[tuple[str, str, str]], out_path: Path) -> None:
    with out_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["actionTimeNs", "transactTimeNs", "action", "actionBy", "symbol", "side", "posSide", "ordType", "ordStatus", "execStatus", "clOrdID", "orderQty", "curPosSize", "execQty", "closedSize", "cumQty", "stopLossRp", "stopPxRp", "priceRp", "execPriceRp", "feeRateRr", "sort"])
        writer.writerows(rows)


if __name__ == "__main__":
    source = Path("ordersCreating\manual\localWebsockets\log_raw.txt")
    target = Path("ordersCreating\manual\localWebsockets\log_raw.csv")

    # Entire day: 2026-02-08 UTC
    day = datetime(2026, 2, 7, tzinfo=timezone.utc)
    start = day
    end = day + timedelta(days=1)

    records = extract_incremental_json_lines(source, start, end)
    rows = iter_orders(records)
    write_csv(rows, target)
