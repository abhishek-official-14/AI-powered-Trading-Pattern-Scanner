// "use client";

// import { motion } from "framer-motion";
// import { useEffect, useMemo, useState } from "react";
// import { ResultsTable } from "@/components/scanner/ResultsTable";
// import { Button } from "@/components/ui/Button";
// import { useScannerStore } from "@/store/scannerStore";

// export default function ScannerPage() {
//   const { detections, loading, error, load, setQuery } = useScannerStore();
//   const [search, setSearch] = useState("");

//   useEffect(() => {
//     void load();
//   }, [load]);

//   const filtered = useMemo(
//     () => detections.filter((detection) => `${detection.symbol} ${detection.pattern}`.toLowerCase().includes(search.toLowerCase())),
//     [detections, search],
//   );

//   return (
//     <motion.div className="grid" initial={{ opacity: 0, y: 12 }} animate={{ opacity: 1, y: 0 }}>
//       <header>
//         <h1>Live Scanner Results</h1>
//         <p className="muted">Filter, search, and sort rule-based detections across NSE/BSE watchlists.</p>
//       </header>
//       <div className="toolbar panel">
//         <input className="input" placeholder="Search symbol or pattern" value={search} onChange={(event) => setSearch(event.target.value)} />
//         <select
//           className="select"
//           onChange={(event) => setQuery(`market=NSE&universe=${event.target.value}&timeframe=1D&min_confidence=60`)}
//         >
//           <option>NIFTY50</option>
//           <option>NIFTY100</option>
//           <option>NIFTY500</option>
//         </select>
//         <Button onClick={() => void load()} disabled={loading}>
//           {loading ? "Scanning..." : "Run Scan"}
//         </Button>
//       </div>
//       {error ? <div className="panel danger">{error}</div> : null}
//       <ResultsTable detections={filtered} />
//     </motion.div>
//   );
// }















// "use client";

// import { motion } from "framer-motion";
// import { useEffect, useMemo, useState } from "react";
// import { ResultsTable } from "@/components/scanner/ResultsTable";
// import { Button } from "@/components/ui/Button";
// import { useScannerStore } from "@/store/scannerStore";

// export default function ScannerPage() {
//   const { detections, loading, error, load, setQuery } =
//     useScannerStore();

//   const [search, setSearch] = useState("");

//   useEffect(() => {
//     void load();
//   }, [load]);

//   const filtered = useMemo(
//     () =>
//       detections.filter((detection) =>
//         `${detection.symbol} ${detection.pattern}`
//           .toLowerCase()
//           .includes(search.toLowerCase())
//       ),
//     [detections, search]
//   );

//   const buySignals = filtered.filter(
//     (d) => d.signal?.includes("BUY")
//   );

//   const sellSignals = filtered.filter(
//     (d) => d.signal?.includes("SELL")
//   );

//   const topSignal =
//     [...filtered].sort(
//       (a, b) =>
//         (b.final_score ?? b.confidence) -
//         (a.final_score ?? a.confidence)
//     )[0];

//   return (
//     <motion.div
//       className="grid"
//       initial={{ opacity: 0, y: 12 }}
//       animate={{ opacity: 1, y: 0 }}
//     >
//       <header>
//         <h1>Live Scanner Results</h1>
//         <p className="muted">
//           AI-powered trading opportunities across NSE/BSE.
//         </p>
//       </header>

//       {/* Stats Cards */}
//       <div
//         className="cards"
//         style={{
//           display: "grid",
//           gridTemplateColumns:
//             "repeat(auto-fit,minmax(220px,1fr))",
//           gap: "16px",
//         }}
//       >
//         <div className="card">
//           <div className="muted">BUY Signals</div>
//           <h2>{buySignals.length}</h2>
//         </div>

//         <div className="card">
//           <div className="muted">SELL Signals</div>
//           <h2>{sellSignals.length}</h2>
//         </div>

//         <div className="card">
//           <div className="muted">Patterns Found</div>
//           <h2>{filtered.length}</h2>
//         </div>

//         <div className="card">
//           <div className="muted">Top Opportunity</div>
//           <h2>{topSignal?.symbol ?? "-"}</h2>
//         </div>
//       </div>

//       {/* Toolbar */}
//       <div className="toolbar panel">
//         <input
//           className="input"
//           placeholder="Search symbol or pattern"
//           value={search}
//           onChange={(event) =>
//             setSearch(event.target.value)
//           }
//         />

//         <select
//           className="select"
//           onChange={(event) =>
//             setQuery(
//               `market=NSE&universe=${event.target.value}&timeframe=1D&min_confidence=60`
//             )
//           }
//         >
//           <option>NIFTY50</option>
//           <option>NIFTY100</option>
//           <option>NIFTY500</option>
//         </select>

//         <Button
//           onClick={() => void load()}
//           disabled={loading}
//         >
//           {loading ? "Scanning..." : "Run Scan"}
//         </Button>
//       </div>

//       {error ? (
//         <div className="panel danger">
//           {error}
//         </div>
//       ) : null}

//       <ResultsTable detections={filtered} />
//     </motion.div>
//   );
// }

















"use client";

import { motion } from "framer-motion";
import { useEffect, useMemo, useState } from "react";
import { ResultsTable } from "@/components/scanner/ResultsTable";
import { Button } from "@/components/ui/Button";
import { useScannerStore } from "@/store/scannerStore";

export default function ScannerPage() {
  const { detections, loading, error, load, setQuery } =
    useScannerStore();

  const [search, setSearch] = useState("");
  const [signalFilter, setSignalFilter] = useState("ALL");
  const [patternFilter, setPatternFilter] = useState("ALL");
  const [sortBy, setSortBy] = useState("score");
  const [breakoutOnly, setBreakoutOnly] = useState(false);

  useEffect(() => {
    void load();
  }, [load]);

  const filtered = useMemo(() => {
    let result = [...detections];

    if (search) {
      result = result.filter((detection) =>
        `${detection.symbol} ${detection.pattern}`
          .toLowerCase()
          .includes(search.toLowerCase())
      );
    }

    if (signalFilter !== "ALL") {
      result = result.filter((detection) =>
        detection.signal?.includes(signalFilter)
      );
    }

    if (patternFilter !== "ALL") {
      result = result.filter(
        (detection) =>
          detection.pattern === patternFilter
      );
    }

    if (breakoutOnly) {
      result = result.filter(
        (detection) => detection.breakout
      );
    }

    result.sort((a, b) => {
      if (sortBy === "score") {
        return (
          (b.final_score ?? b.confidence) -
          (a.final_score ?? a.confidence)
        );
      }

      if (sortBy === "symbol") {
        return a.symbol.localeCompare(b.symbol);
      }

      return 0;
    });

    return result;
  }, [
    detections,
    search,
    signalFilter,
    patternFilter,
    breakoutOnly,
    sortBy,
  ]);

  const buySignals = filtered.filter((d) =>
    d.signal?.includes("BUY")
  );

  const sellSignals = filtered.filter((d) =>
    d.signal?.includes("SELL")
  );

  const topSignal =
    [...filtered].sort(
      (a, b) =>
        (b.final_score ?? b.confidence) -
        (a.final_score ?? a.confidence)
    )[0];

  const uniquePatterns = [
    ...new Set(
      detections.map((item) => item.pattern)
    ),
  ];

  return (
    <motion.div
      className="grid"
      initial={{ opacity: 0, y: 12 }}
      animate={{ opacity: 1, y: 0 }}
    >
      <header>
        <h1>Live Scanner Results</h1>
        <p className="muted">
          AI-powered trading opportunities across NSE/BSE.
        </p>
      </header>

      <div
        className="cards"
        style={{
          display: "grid",
          gridTemplateColumns:
            "repeat(auto-fit,minmax(220px,1fr))",
          gap: "16px",
        }}
      >
        <div className="card">
          <div className="muted">
            🟢 BUY Signals
          </div>
          <h2>{buySignals.length}</h2>
        </div>

        <div className="card">
          <div className="muted">
            🔴 SELL Signals
          </div>
          <h2>{sellSignals.length}</h2>
        </div>

        <div className="card">
          <div className="muted">
            📊 Patterns Found
          </div>
          <h2>{filtered.length}</h2>
        </div>

        <div className="card">
          <div className="muted">
            🏆 Top Opportunity
          </div>
          <h2>{topSignal?.symbol ?? "-"}</h2>
          <small>
            {topSignal?.signal ?? "-"}
          </small>
        </div>
      </div>

      <div className="toolbar panel">

        <input
          className="input"
          placeholder="Search symbol or pattern"
          value={search}
          onChange={(e) =>
            setSearch(e.target.value)
          }
        />

        <select
          className="select"
          value={signalFilter}
          onChange={(e) =>
            setSignalFilter(e.target.value)
          }
        >
          <option value="ALL">
            All Signals
          </option>
          <option value="BUY">
            BUY
          </option>
          <option value="SELL">
            SELL
          </option>
        </select>

        <select
          className="select"
          value={patternFilter}
          onChange={(e) =>
            setPatternFilter(e.target.value)
          }
        >
          <option value="ALL">
            All Patterns
          </option>

          {uniquePatterns.map((pattern) => (
            <option
              key={pattern}
              value={pattern}
            >
              {pattern}
            </option>
          ))}
        </select>

        <select
          className="select"
          value={sortBy}
          onChange={(e) =>
            setSortBy(e.target.value)
          }
        >
          <option value="score">
            Sort By Score
          </option>
          <option value="symbol">
            Sort By Symbol
          </option>
        </select>

        <label
          style={{
            display: "flex",
            alignItems: "center",
            gap: 8,
            whiteSpace: "nowrap",
          }}
        >
          <input
            type="checkbox"
            checked={breakoutOnly}
            onChange={(e) =>
              setBreakoutOnly(
                e.target.checked
              )
            }
          />
          Breakouts Only
        </label>

        <select
          className="select"
          onChange={(event) =>
            setQuery(
              `market=NSE&universe=${event.target.value}&timeframe=1D&min_confidence=60`
            )
          }
        >
          <option>NIFTY50</option>
          <option>NIFTY100</option>
          <option>NIFTY500</option>
        </select>

        <Button
          onClick={() => void load()}
          disabled={loading}
        >
          {loading
            ? "Scanning..."
            : "Run Scan"}
        </Button>

      </div>

      {error ? (
        <div className="panel danger">
          {error}
        </div>
      ) : null}

      <ResultsTable
        detections={filtered}
      />
    </motion.div>
  );
}