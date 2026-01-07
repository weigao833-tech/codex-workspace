#!/usr/bin/env python3
import akshare as ak
import pandas as pd


def main() -> None:
    data = ak.stock_zh_a_spot_em()

    required_cols = {"代码", "名称", "涨跌幅", "量比"}
    missing = required_cols - set(data.columns)
    if missing:
        raise ValueError(f"缺少必要字段: {', '.join(sorted(missing))}")

    df = data.copy()
    df["涨跌幅"] = pd.to_numeric(df["涨跌幅"], errors="coerce")
    df["量比"] = pd.to_numeric(df["量比"], errors="coerce")

    filtered = df[(df["涨跌幅"] > 3) & (df["量比"] > 1.5)]
    top10 = filtered.sort_values("涨跌幅", ascending=False).head(10)

    if top10.empty:
        print("没有满足条件的股票")
        return

    print(top10[["代码", "名称", "涨跌幅", "量比"]].to_string(index=False))


if __name__ == "__main__":
    main()
