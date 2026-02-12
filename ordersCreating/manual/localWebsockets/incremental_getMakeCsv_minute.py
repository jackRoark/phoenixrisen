# from log_raw.txt, extract a specific day from orders_p and convert to csv to 
# view in sheets to use filters see wehootOutpook sheet in wd-20-1

from __future__ import annotations

import csv
import json
import re
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Iterable
from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[3] / 'commonToAll'))
from myFunctions import fn_epochIso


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
        for lineno, line in enumerate(f, start=1):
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
                payload_str = line[payload_start:].strip()
                record = json.loads(payload_str)
                record["_log_lineno"] = lineno
                yield record
            except (ValueError, json.JSONDecodeError):
                continue


def iter_orders(
    records: Iterable[dict[str, Any]],
) -> Iterable[tuple[str, str, str, int]]:
    for record in records:
        try:
            sequence = record["sequence"]
            lineNo   = record["_log_lineno"]
        except KeyError:
            continue

        orders = record.get("orders_p")
        if not isinstance(orders, list):
            continue

        for order in orders:
            try:
                yield (
                    str(fn_epochIso(order["actionTimeNs"]  ))[5:26],
                    str(fn_epochIso(order["transactTimeNs"]))[5:26],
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
                    lineNo
                )

            except KeyError:
                continue



def write_csv(rows: Iterable[tuple[str, str, str]], out_path: Path) -> None:
    with out_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["actionTimeNs", "transactTimeNs", "action", "actionBy", "symbol", "side", "posSide", "ordType", "ordStatus", "execStatus", "clOrdID", "orderQty", "curPosSize", "execQty", "closedSize", "cumQty", "stopLossRp", "stopPxRp", "priceRp", "execPriceRp", "feeRateRr", "sequence", "lineNo"])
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
    print(f'"D:\_\gitRepos\phoenixRisen\ordersCreating\manual\localWebsockets\log_raw.csv"')

