import pandas as pd
from django.http import JsonResponse, HttpResponseBadRequest
from django.shortcuts import render
from django.views.decorators.http import require_POST
from django.views.decorators.csrf import ensure_csrf_cookie

# ---------- UI page ----------
@ensure_csrf_cookie
def forecast_view(request):
    # পেজে ঢুকলেই CSRF cookie সেট হবে
    return render(request, "demandForecast.html")

# ---------- helpers ----------
def _parse_product_csv(file_obj):
    """
    CSV accepted columns:
      - date, product, qty
      OR
      - date, product_name, qty
      OR
      - date, name, qty
      OR
      - date, sku, qty   (fallback, sku = product)

    - date: YYYY-MM-DD
    - qty : number
    """
    try:
        df = pd.read_csv(file_obj)
    except Exception:
        file_obj.seek(0)
        df = pd.read_csv(file_obj, encoding_errors="ignore")

    df.columns = [c.strip().lower() for c in df.columns]

    # map product-like column to 'product'
    product_col = None
    for cand in ("product", "product_name", "name", "sku"):
        if cand in df.columns:
            product_col = cand
            break

    if product_col is None or "date" not in df.columns or "qty" not in df.columns:
        raise ValueError("CSV must contain: date, <product|product_name|name|sku>, qty")

    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df = df.dropna(subset=["date"])
    df["qty"] = pd.to_numeric(df["qty"], errors="coerce").fillna(0.0)
    df["product"] = df[product_col].astype(str).str.strip()

    # same day+product multiple rows ⇒ sum
    df = (df.groupby(["date","product"], as_index=False)["qty"].sum()
            .sort_values(["product","date"]))

    if df.empty:
        raise ValueError("No valid rows after parsing.")
    return df

def _predict_next_day_per_product(df: pd.DataFrame):
    """
    প্রতি product-এর জন্য last_date + 1 দিনের প্রেডিকশন।
    পদ্ধতি: শেষ 28 দিনের weekday-mean (মিসিং দিন = 0), ডেটা কম হলে simple mean।
    """
    last_date = df["date"].max().normalize()
    next_date = last_date + pd.Timedelta(days=1)

    results = []
    for product, sdf in df.groupby("product"):
        # শেষ 28 দিনের daily সিরিজ (মিসিং দিন=0)
        idx = pd.date_range(last_date - pd.Timedelta(days=27), last_date, freq="D")
        s = (sdf.set_index("date")["qty"]
               .resample("D").sum()
               .reindex(idx, fill_value=0.0))

        if len(s) == 0:
            pred = 0.0
        else:
            dow_means = s.groupby(s.index.dayofweek).mean()
            pred = float(dow_means.get(next_date.dayofweek, s.mean()))

        results.append({
            "product": product,
            "date": next_date.strftime("%Y-%m-%d"),
            "pred": round(pred, 2),
        })

    # Product by name ascending
    results.sort(key=lambda x: x["product"])
    return results

# ---------- API ----------
@require_POST
def run_sku_forecast(request):
    # Debug logs (server console)
    try:
        print(">> FILE KEYS:", list(request.FILES.keys()))
        print(">> POST KEYS:", list(request.POST.keys()))
    except Exception:
        pass

    f = request.FILES.get("csv")
    if not f:
        return HttpResponseBadRequest("CSV file (field 'csv') is required.")

    try:
        df = _parse_product_csv(f)
        rows = _predict_next_day_per_product(df)   # [{product, date, pred}, ...]
        return JsonResponse({"rows": rows})
    except Exception as e:
        import traceback; traceback.print_exc()
        return HttpResponseBadRequest(str(e))
