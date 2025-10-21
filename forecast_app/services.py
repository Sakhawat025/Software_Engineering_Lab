import calendar, csv, io, math
from collections import defaultdict, OrderedDict
from datetime import date, datetime, timedelta
from typing import Dict, List, Any, Tuple

def _days_in(y: int, m: int) -> int:
    return calendar.monthrange(y, m)[1]

def _prev_year_month(y: int, m: int) -> Tuple[int,int]:
    return (y-1, 12) if m == 1 else (y, m-1)

def parse_csv_text(csv_text: str) -> List[Dict[str, str]]:
    """
    CSV columns: date,qty  অথবা date,sku,qty
    date format: YYYY-MM-DD (best)
    """
    f = io.StringIO(csv_text.strip())
    rdr = csv.DictReader(f)
    rows = []
    for r in rdr:
        row = {k.strip().lower(): (v.strip() if v is not None else "") for k,v in r.items()}
        if "date" not in row or ("qty" not in row and "quantity" not in row):
            continue
        row["qty"] = row.get("qty") or row.get("quantity") or "0"
        rows.append(row)
    return rows

def daily_series(rows: List[Dict[str, str]], sku: str = None) -> "OrderedDict[date,int]":
    """
    ইনপুট রো থেকে প্রতিদিনের ডিমান্ড (sum) সিরিজ বানাই।
    গ্যাপ থাকলে 0 ধরে।
    """
    buckets = defaultdict(int)
    min_d, max_d = None, None

    for r in rows:
        if sku and r.get("sku","") != sku:
            continue
        d = datetime.fromisoformat(r["date"]).date()
        q = int(float(r["qty"]))
        buckets[d] += q
        min_d = d if (min_d is None or d < min_d) else min_d
        max_d = d if (max_d is None or d > max_d) else max_d

    if min_d is None:
        return OrderedDict()

    series = OrderedDict()
    cur = min_d
    while cur <= max_d:
        series[cur] = buckets.get(cur, 0)
        cur += timedelta(days=1)
    return series

def _wma_forecast(history: List[float], horizon: int, window: int = 7) -> List[int]:
    """Weighted moving average (recent days get higher weight)."""
    series = history[:]
    for _ in range(horizon):
        last = series[-window:] if len(series) >= window else series[:]
        if not last:
            pred = 0
        else:
            weights = list(range(1, len(last)+1))
            pred = round(sum(v*w for v,w in zip(last, weights)) / sum(weights))
        series.append(pred)
    return series[-horizon:]

def conf_interval(forecast: List[int], history: List[int], window: int = 7, z: float = 1.28) -> Tuple[List[int], List[int]]:
    """
    সিম্পল ইন্টারভাল: সাম্প্রতিক রোলিং স্ট্যান্ডার্ড ডেভ. দিয়ে ~80% (z=1.28)
    """
    if len(history) < 2:
        std = 2.0
    else:
        mean = sum(history[-window:]) / max(1, min(window, len(history)))
        var = sum((x-mean)**2 for x in history[-window:]) / max(1, min(window, len(history)))
        std = max(1.0, var**0.5)

    lower = [max(0, round(f - z*std)) for f in forecast]
    upper = [round(f + z*std) for f in forecast]
    return lower, upper

def build_month_from_history(hist_series: "OrderedDict[date,int]", year: int, month: int) -> Dict[str, Any]:
    """
    আউটপুট: labels(1..D), previous (prev month), forecast (month), lower/upper
    """
    dim = _days_in(year, month)
    labels = [str(d) for d in range(1, dim+1)]

    # previous month map
    py, pm = _prev_year_month(year, month)
    prev_map = {d.day: q for d, q in hist_series.items() if d.year == py and d.month == pm}
    previous = [prev_map.get(d, None) for d in range(1, dim+1)]

    # rolling history শেষ দিন = মাস শুরুর আগের দিন
    end_prev = date(year, month, 1) - timedelta(days=1)
    history = [q for d, q in hist_series.items() if d <= end_prev][-90:]  # last 90 days

    if not history:
        history = [12,14,11,13,15,12,16,14,13,15,17,12,14]

    forecast = _wma_forecast(history, dim, window=7)
    lower, upper = conf_interval(forecast, history, window=7, z=1.28)

    return {
        "labels": labels,
        "previous": previous,
        "forecast": forecast,
        "lower": lower,
        "upper": upper,
        "meta": {"year": year, "month": month, "method": "WMA(7d) + ~80% CI"}
    }

def kpis(forecast: List[int]) -> Dict[str, Any]:
    total_30 = sum(forecast[:30])
    avg = total_30 / 30 if forecast[:30] else 0
    # CV দিয়ে আনুমানিক রিস্ক
    if len(forecast) >= 7:
        mean7 = sum(forecast[:7])/7
        var7 = sum((x-mean7)**2 for x in forecast[:7])/7
        cv = (var7**0.5)/mean7 if mean7 else 0
    else:
        cv = 0.2
    risk = "Low" if cv < 0.15 else ("Medium" if cv < 0.30 else "High")
    return {"next_30_total": int(total_30), "stockout_risk": risk}
