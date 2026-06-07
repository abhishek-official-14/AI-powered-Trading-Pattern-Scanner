"use client";

import { motion } from "framer-motion";
import { useEffect, useMemo, useState } from "react";
import { ResultsTable } from "@/components/scanner/ResultsTable";
import { Button } from "@/components/ui/Button";
import { useScannerStore } from "@/store/scannerStore";

export default function ScannerPage() {
  const { detections, loading, error, load, setQuery } = useScannerStore();
  const [search, setSearch] = useState("");

  useEffect(() => {
    void load();
  }, [load]);

  const filtered = useMemo(
    () => detections.filter((detection) => `${detection.symbol} ${detection.pattern}`.toLowerCase().includes(search.toLowerCase())),
    [detections, search],
  );

  return (
    <motion.div className="grid" initial={{ opacity: 0, y: 12 }} animate={{ opacity: 1, y: 0 }}>
      <header>
        <h1>Live Scanner Results</h1>
        <p className="muted">Filter, search, and sort rule-based detections across NSE/BSE watchlists.</p>
      </header>
      <div className="toolbar panel">
        <input className="input" placeholder="Search symbol or pattern" value={search} onChange={(event) => setSearch(event.target.value)} />
        <select
          className="select"
          onChange={(event) => setQuery(`market=NSE&universe=${event.target.value}&timeframe=1D&min_confidence=60`)}
        >
          <option>NIFTY50</option>
          <option>NIFTY100</option>
          <option>NIFTY500</option>
        </select>
        <Button onClick={() => void load()} disabled={loading}>
          {loading ? "Scanning..." : "Run Scan"}
        </Button>
      </div>
      {error ? <div className="panel danger">{error}</div> : null}
      <ResultsTable detections={filtered} />
    </motion.div>
  );
}
