#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Business analytics toolkit: one command turns a sales/transactions file into
KPIs, Pareto (ABC), RFM segments, cohort retention, trend + forecast, breakdowns,
anomalies, charts, an Excel workbook and an Arabic Markdown report.

Usage:
  python3 biz_analyze.py data.csv OUT_DIR [--date COL --customer COL --amount COL
                         --product COL --qty COL --cost COL --channel COL --region COL]

Columns are auto-detected (English or Arabic names) when not given.
Needs: pandas numpy matplotlib openpyxl
"""
import argparse, json, os, sys
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

CANDIDATES = {
    "date": ["date", "order_date", "invoice_date", "created_at", "التاريخ", "تاريخ", "تاريخ الطلب", "تاريخ الفاتورة"],
    "customer": ["customer_id", "customer", "client", "client_id", "العميل", "رقم العميل", "اسم العميل"],
    "amount": ["amount", "revenue", "sales", "total", "net_sales", "المبلغ", "الإجمالي", "المبيعات", "القيمة"],
    "product": ["product", "item", "sku", "product_name", "المنتج", "الصنف", "اسم المنتج"],
    "qty": ["quantity", "qty", "units", "الكمية"],
    "cost": ["cost", "cogs", "التكلفة"],
    "channel": ["channel", "source", "القناة", "المصدر"],
    "region": ["region", "city", "branch", "المنطقة", "المدينة", "الفرع"],
}


def detect(df, key, given):
    if given:
        if given not in df.columns:
            sys.exit(f"Column not found: {given}. Available: {list(df.columns)}")
        return given
    low = {c.strip().lower(): c for c in df.columns}
    for cand in CANDIDATES[key]:
        if cand.lower() in low:
            return low[cand.lower()]
    return None


def fmt(x):
    return f"{x:,.0f}" if abs(x) >= 100 else f"{x:,.2f}"


def save_chart(fig, path):
    fig.tight_layout(); fig.savefig(path, dpi=150); plt.close(fig)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file"); ap.add_argument("out")
    for k in CANDIDATES:
        ap.add_argument(f"--{k}")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    df = pd.read_excel(a.file) if a.file.lower().endswith((".xlsx", ".xls")) else pd.read_csv(a.file)
    cols = {k: detect(df, k, getattr(a, k)) for k in CANDIDATES}
    for req in ("date", "amount"):
        if not cols[req]:
            sys.exit(f"Could not detect the '{req}' column. Pass --{req} COLUMN. Columns: {list(df.columns)}")

    # ---------- data quality ----------
    n0 = len(df)
    df[cols["date"]] = pd.to_datetime(df[cols["date"]], errors="coerce")
    df[cols["amount"]] = pd.to_numeric(df[cols["amount"]], errors="coerce")
    quality = {
        "rows": n0,
        "bad_dates": int(df[cols["date"]].isna().sum()),
        "bad_amounts": int(df[cols["amount"]].isna().sum()),
        "duplicates": int(df.duplicated().sum()),
        "negative_amounts": int((df[cols["amount"]] < 0).sum()),
    }
    df = df.dropna(subset=[cols["date"], cols["amount"]]).drop_duplicates()
    D, A, C, P = cols["date"], cols["amount"], cols["customer"], cols["product"]
    df["_month"] = df[D].dt.to_period("M")

    sheets, md, charts = {}, [], []
    # ---------- KPIs ----------
    k = {"الإيرادات": df[A].sum(), "عدد العمليات": len(df)}
    k["متوسط قيمة العملية"] = k["الإيرادات"] / max(k["عدد العمليات"], 1)
    if C:
        k["عدد العملاء"] = df[C].nunique()
        k["متوسط الإيراد لكل عميل"] = k["الإيرادات"] / max(k["عدد العملاء"], 1)
        rep = df.groupby(C)[D].nunique()
        k["نسبة العملاء المتكررين %"] = 100 * (rep > 1).mean()
    if cols["qty"]:
        k["الوحدات المباعة"] = pd.to_numeric(df[cols["qty"]], errors="coerce").sum()
    if cols["cost"]:
        cost = pd.to_numeric(df[cols["cost"]], errors="coerce").sum()
        k["هامش الربح الإجمالي %"] = 100 * (k["الإيرادات"] - cost) / k["الإيرادات"] if k["الإيرادات"] else 0
    period = f"{df[D].min():%Y-%m-%d} إلى {df[D].max():%Y-%m-%d}"
    sheets["KPIs"] = pd.DataFrame({"المؤشر": list(k), "القيمة": [round(v, 2) for v in k.values()]})

    # ---------- monthly trend ----------
    m = df.groupby("_month").agg(revenue=(A, "sum"), orders=(A, "size"))
    if C:
        m["customers"] = df.groupby("_month")[C].nunique()
    m["mom_growth_%"] = m["revenue"].pct_change() * 100
    z = (m["revenue"] - m["revenue"].mean()) / (m["revenue"].std(ddof=0) or 1)
    m["anomaly"] = np.where(z.abs() > 2, "شاذ", "")
    # simple forecast: linear trend on the last up-to-12 months
    y = m["revenue"].values[-12:]
    fc = []
    if len(y) >= 3:
        x = np.arange(len(y)); b, c0 = np.polyfit(x, y, 1)
        resid = y - (b * x + c0); s = resid.std(ddof=1) if len(y) > 2 else 0
        last = m.index[-1]
        for h in range(1, 4):
            v = b * (len(y) - 1 + h) + c0
            fc.append({"month": str(last + h), "forecast": max(v, 0), "low": max(v - 1.96 * s, 0), "high": v + 1.96 * s})
    sheets["Monthly"] = m.reset_index().assign(_month=lambda t: t["_month"].astype(str))
    if fc:
        sheets["Forecast"] = pd.DataFrame(fc)
    fig, ax = plt.subplots(figsize=(9, 4))
    ax.plot(m.index.astype(str), m["revenue"], marker="o", label="Revenue")
    if fc:
        ax.plot([f["month"] for f in fc], [f["forecast"] for f in fc], "--", marker="o", label="Forecast (linear)")
        ax.fill_between([f["month"] for f in fc], [f["low"] for f in fc], [f["high"] for f in fc], alpha=.15)
    ax.set_title("Monthly revenue and 3-month forecast"); ax.legend(); ax.tick_params(axis="x", rotation=45)
    save_chart(fig, os.path.join(a.out, "01_monthly_revenue.png")); charts.append("01_monthly_revenue.png")

    # ---------- Pareto / ABC ----------
    def abc(col, label):
        g = df.groupby(col)[A].sum().sort_values(ascending=False)
        share = g.cumsum() / g.sum()
        t = pd.DataFrame({"revenue": g, "cum_share_%": share * 100})
        t["class"] = np.where(share <= .8, "A", np.where(share <= .95, "B", "C"))
        top_n = int((share <= .8).sum()) + 1
        return t, top_n, len(g)
    pareto = {}
    for col, label in ((P, "products"), (C, "customers")):
        if col:
            t, top_n, n = abc(col, label)
            sheets[f"ABC_{label}"] = t.reset_index()
            pareto[label] = (top_n, n)
    if P:
        g = df.groupby(P)[A].sum().sort_values(ascending=False).head(10)
        fig, ax = plt.subplots(figsize=(9, 4)); ax.barh(g.index.astype(str)[::-1], g.values[::-1])
        ax.set_title("Top 10 products by revenue"); save_chart(fig, os.path.join(a.out, "02_top_products.png"))
        charts.append("02_top_products.png")

    # ---------- RFM ----------
    rfm_summary = None
    if C:
        ref = df[D].max() + pd.Timedelta(days=1)
        r = df.groupby(C).agg(recency=(D, lambda s: (ref - s.max()).days), frequency=(D, "nunique"), monetary=(A, "sum"))
        def score(s, rev=False):
            ranks = s.rank(method="first", ascending=not rev)
            return pd.qcut(ranks, 5, labels=[1, 2, 3, 4, 5]).astype(int) if len(s) >= 5 else pd.Series(3, index=s.index)
        r["R"] = score(r["recency"], rev=True); r["F"] = score(r["frequency"]); r["M"] = score(r["monetary"])
        def seg(row):
            if row.R >= 4 and row.F >= 4: return "أبطال"
            if row.R >= 3 and row.F >= 3: return "عملاء أوفياء"
            if row.R >= 4 and row.F <= 2: return "عملاء جدد واعدون"
            if row.R <= 2 and row.F >= 3: return "في خطر الفقد"
            if row.R <= 2 and row.F <= 2: return "خاملون"
            return "يحتاجون اهتمامًا"
        r["segment"] = r.apply(seg, axis=1)
        sheets["RFM"] = r.reset_index()
        rfm_summary = r.groupby("segment").agg(customers=("monetary", "size"), revenue=("monetary", "sum")).sort_values("revenue", ascending=False)
        rfm_summary["revenue_share_%"] = 100 * rfm_summary["revenue"] / rfm_summary["revenue"].sum()
        sheets["RFM_summary"] = rfm_summary.reset_index()

        # ---------- cohorts ----------
        first = df.groupby(C)["_month"].min().rename("cohort")
        dd = df.join(first, on=C)
        dd["age"] = (dd["_month"] - dd["cohort"]).apply(lambda x: x.n)
        coh = dd.groupby(["cohort", "age"])[C].nunique().unstack(fill_value=0)
        ret = coh.div(coh[0], axis=0) * 100
        last_m = df["_month"].max()
        for coh_m in ret.index:  # hide months not observed yet (they are unknown, not 0%)
            for age in ret.columns:
                if (coh_m + age) > last_m:
                    ret.loc[coh_m, age] = np.nan
        sheets["Cohort_retention_%"] = ret.round(1).reset_index().assign(cohort=lambda t: t["cohort"].astype(str))
        fig, ax = plt.subplots(figsize=(9, 4.5))
        im = ax.imshow(ret.values[:, :12], aspect="auto", cmap="YlGn", vmin=0, vmax=100)
        ax.set_yticks(range(len(ret))); ax.set_yticklabels(ret.index.astype(str))
        ax.set_xlabel("Months since first purchase"); ax.set_title("Cohort retention %"); fig.colorbar(im)
        save_chart(fig, os.path.join(a.out, "03_cohort_retention.png")); charts.append("03_cohort_retention.png")

    # ---------- breakdowns ----------
    for key in ("channel", "region"):
        col = cols[key]
        if col:
            g = df.groupby(col)[A].agg(["sum", "size", "mean"]).sort_values("sum", ascending=False)
            g.columns = ["revenue", "orders", "avg_order"]
            g["share_%"] = 100 * g["revenue"] / g["revenue"].sum()
            sheets[f"By_{key}"] = g.reset_index()

    # ---------- outputs ----------
    with pd.ExcelWriter(os.path.join(a.out, "analysis.xlsx")) as xw:
        for name, t in sheets.items():
            t.to_excel(xw, sheet_name=name[:31], index=False)

    md += [f"# تقرير تحليل بيانات الأعمال", "", f"**الفترة:** {period}", "",
           "## جودة البيانات", "",
           f"- الصفوف: {quality['rows']:,}، تواريخ غير صالحة: {quality['bad_dates']}، مبالغ غير صالحة: {quality['bad_amounts']}، مكررات: {quality['duplicates']}، مبالغ سالبة (مرتجعات محتملة): {quality['negative_amounts']}", "",
           "## المؤشرات الرئيسية", ""] + [f"- **{kk}:** {fmt(v)}" for kk, v in k.items()]
    md += ["", "## الاتجاه الشهري", "",
           f"- أعلى شهر: {m['revenue'].idxmax()} ({fmt(m['revenue'].max())})، وأدنى شهر: {m['revenue'].idxmin()} ({fmt(m['revenue'].min())}).",
           f"- آخر نمو شهري: {m['mom_growth_%'].iloc[-1]:.1f}%." if len(m) > 1 else ""]
    an = m[m["anomaly"] != ""]
    if len(an):
        md.append(f"- أشهر شاذة إحصائيًا (أكثر من انحرافين معياريين): {', '.join(map(str, an.index))}. تحقق من سببها (حملة، موسم، خطأ إدخال).")
    if fc:
        md.append(f"- توقع مبدئي للأشهر الثلاثة القادمة (اتجاه خطي، استرشادي): " + "، ".join(f"{f['month']}: {fmt(f['forecast'])}" for f in fc) + ".")
    if pareto:
        md += ["", "## تركز الإيرادات (باريتو)", ""]
        for lbl, (top_n, n) in pareto.items():
            name = "المنتجات" if lbl == "products" else "العملاء"
            md.append(f"- {top_n} من أصل {n} من {name} ({100*top_n/n:.0f}%) تحقق 80% من الإيرادات.")
    if rfm_summary is not None:
        md += ["", "## شرائح العملاء (RFM)", "", "| الشريحة | العملاء | حصة الإيراد |", "|---|---|---|"]
        md += [f"| {s} | {int(rw.customers)} | {rw['revenue_share_%']:.1f}% |" for s, rw in rfm_summary.iterrows()]
    md += ["", "## الملفات", "", "- `analysis.xlsx`: كل الجداول.", *[f"- `{c}`" for c in charts], "",
           "> هذا تحليل آلي أولي. قبل اعتماد أي قرار راجع السياق التجاري، وتحقق من الحالات الشاذة."]
    open(os.path.join(a.out, "report.md"), "w", encoding="utf-8").write("\n".join(x for x in md if x is not None))
    json.dump({"columns": cols, "quality": quality, "kpis": {kk: float(v) for kk, v in k.items()}},
              open(os.path.join(a.out, "summary.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print("OK:", a.out, "| sheets:", list(sheets), "| charts:", charts)


if __name__ == "__main__":
    main()
