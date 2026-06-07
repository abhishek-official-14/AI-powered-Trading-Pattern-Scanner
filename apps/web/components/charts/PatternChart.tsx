"use client";
import { createChart, type IChartApi } from "lightweight-charts";
import { useEffect, useRef } from "react";

export function PatternChart() {
  const ref = useRef<HTMLDivElement>(null);
  useEffect(() => {
    if (!ref.current) return;
    const chart: IChartApi = createChart(ref.current, { height: 320, layout: { background: { color: "transparent" }, textColor: "#CBD5E1" }, grid: { vertLines: { color: "rgba(148,163,184,.12)" }, horzLines: { color: "rgba(148,163,184,.12)" } } });
    const series = chart.addCandlestickSeries({ upColor: "#22C55E", downColor: "#EF4444", borderVisible: false, wickUpColor: "#22C55E", wickDownColor: "#EF4444" });
    series.setData(Array.from({ length: 80 }, (_, i) => { const base = 100 + Math.sin(i / 8) * 8 + i * .25; return { time: `2024-01-${String((i % 28) + 1).padStart(2, "0")}`, open: base - 1, high: base + 3, low: base - 3, close: base + Math.sin(i) * 2 }; }));
    chart.timeScale().fitContent();
    return () => chart.remove();
  }, []);
  return <div ref={ref} className="panel" />;
}
