"use client";

import { createChart, IChartApi } from "lightweight-charts";
import { useEffect, useRef } from "react";

export function PatternChart() {
  const ref = useRef<HTMLDivElement>(null);

  useEffect(() => {
    if (!ref.current) return;

    const chart: IChartApi = createChart(ref.current, {
      height: 320,
      layout: {
        background: { color: "transparent" },
        textColor: "#CBD5E1",
      },
    });

    const series = chart.addCandlestickSeries();

    const data = [];

    for (let i = 0; i < 80; i++) {
      const base = 100 + Math.sin(i / 8) * 8 + i * 0.25;

      data.push({
        time: (1704067200 + i * 86400) as any,
        open: base - 1,
        high: base + 3,
        low: base - 3,
        close: base + Math.sin(i) * 2,
      });
    }

    series.setData(data);

    chart.timeScale().fitContent();

    return () => chart.remove();
  }, []);

  return <div ref={ref} className="panel" />;
}