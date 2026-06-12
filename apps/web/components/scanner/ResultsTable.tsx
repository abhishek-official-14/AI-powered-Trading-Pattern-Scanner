// import { confidenceColor } from "@/lib/utils";
// import type { PatternDetection } from "@/types/scanner";

// export function ResultsTable({ detections }: { detections: PatternDetection[] }) {
//   return (
//     <div className="panel table-wrap">
//       <table className="table">
//         <thead>
//           <tr>
//             <th>Stock</th>
//             <th>Pattern</th>
//             <th>Timeframe</th>
//             <th>Confidence</th>
//             <th>Breakout</th>
//             <th>Volume</th>
//             <th>Chart</th>
//           </tr>
//         </thead>
//         <tbody>
//           {detections.map((detection, index) => (
//             <tr key={`${detection.symbol}-${detection.pattern}-${index}`}>
//               <td>{detection.symbol}</td>
//               <td>{detection.pattern}</td>
//               <td>{detection.timeframe}</td>
//               <td style={{ color: confidenceColor(detection.confidence) }}>{detection.confidence.toFixed(0)}%</td>
//               <td className={detection.breakout ? "accent" : "muted"}>{detection.breakout ? "Confirmed" : "Building"}</td>
//               <td>{detection.volume_confirmation ? "Spike" : "Normal"}</td>
//               <td>
//                 {detection.screenshot_url ? (
//                   <a className="badge" href={detection.screenshot_url}>
//                     Open
//                   </a>
//                 ) : (
//                   <span className="muted">Queued</span>
//                 )}
//               </td>
//             </tr>
//           ))}
//         </tbody>
//       </table>
//     </div>
//   );
// }

// import type { PatternDetection } from "@/types/scanner";

// export function ResultsTable({
//   detections,
// }: {
//   detections: PatternDetection[];
// }) {
//   return (
//     <div className="panel table-wrap">
//       <table className="table">
//         <thead>
//           <tr>
//             <th>Stock</th>
//             <th>Signal</th>
//             <th>Pattern</th>
//             <th>Score</th>
//             <th>Entry</th>
//             <th>SL</th>
//             <th>T1</th>
//             <th>T2</th>
//             <th>RSI</th>
//             <th>Trend</th>
//             <th>Chart</th>
//           </tr>
//         </thead>

//         <tbody>
//           {detections.map((detection, index) => {
//             const signalClass =
//               detection.signal?.includes("BUY")
//                 ? "signal-buy"
//                 : detection.signal?.includes("SELL")
//                 ? "signal-sell"
//                 : "signal-neutral";

//             return (
//               <tr
//                 key={`${detection.symbol}-${detection.pattern}-${index}`}
//               >
//                 <td>
//                   <strong>{detection.symbol}</strong>
//                 </td>

//                 <td>
//                   <span className={signalClass}>
//                     {detection.signal}
//                   </span>
//                 </td>

//                 <td>{detection.pattern}</td>

//                 <td>
//                   {detection.final_score
//                     ? `${detection.final_score}%`
//                     : `${detection.confidence}%`}
//                 </td>

//                 <td>
//                   {detection.entry
//                     ? detection.entry.toFixed(2)
//                     : "-"}
//                 </td>

//                 <td>
//                   {detection.stoploss
//                     ? detection.stoploss.toFixed(2)
//                     : "-"}
//                 </td>

//                 <td>
//                   {detection.target1
//                     ? detection.target1.toFixed(2)
//                     : "-"}
//                 </td>

//                 <td>
//                   {detection.target2
//                     ? detection.target2.toFixed(2)
//                     : "-"}
//                 </td>

//                 <td>
//                   {detection.rsi
//                     ? detection.rsi.toFixed(1)
//                     : "-"}
//                 </td>

//                 <td>{detection.trend ?? "-"}</td>

//                 <td>
//                   {detection.screenshot_url ? (
//                     <a
//                       className="badge"
//                       href={detection.screenshot_url}
//                       target="_blank"
//                       rel="noreferrer"
//                     >
//                       View
//                     </a>
//                   ) : (
//                     <span className="muted">
//                       No Chart
//                     </span>
//                   )}
//                 </td>
//               </tr>
//             );
//           })}
//         </tbody>
//       </table>
//     </div>
//   );
// }












import type { PatternDetection } from "@/types/scanner";

export function ResultsTable({
  detections,
}: {
  detections: PatternDetection[];
}) {
  return (
    <div className="panel table-wrap">
      <table className="table">
        <thead>
          <tr>
            <th>Stock</th>
            <th>Signal</th>
            <th>Direction</th>
            <th>Pattern</th>
            <th>Probability</th>
            <th>Score</th>
            <th>Entry</th>
            <th>SL</th>
            <th>T1</th>
            <th>T2</th>
            <th>R:R</th>
            <th>RSI</th>
            <th>Trend</th>
            <th>Volume</th>
            <th>Chart</th>
          </tr>
        </thead>

        <tbody>
          {detections.map((detection, index) => {
            const signalClass = detection.signal?.includes("BUY")
              ? "signal-buy"
              : detection.signal?.includes("SELL")
                ? "signal-sell"
                : "signal-neutral";

            const directionClass =
              detection.direction === "bullish"
                ? "signal-buy"
                : detection.direction === "bearish"
                  ? "signal-sell"
                  : "signal-neutral";

            return (
              <tr
                key={`${detection.symbol}-${detection.pattern}-${index}`}
              >
                <td>
                  <strong>{detection.symbol}</strong>
                </td>

                <td>
                  <span className={signalClass}>
                    {detection.signal}
                  </span>
                </td>

                <td>
                  <span className={directionClass}>
                    {detection.direction?.toUpperCase()}
                  </span>
                </td>

                <td>{detection.pattern}</td>

                <td>
                  {detection.probability != null
                    ? `${detection.probability}%`
                    : "-"}
                </td>

                <td>
                  {detection.final_score != null
                    ? `${detection.final_score}%`
                    : `${detection.confidence}%`}
                </td>

                <td>
                  {detection.entry != null
                    ? detection.entry.toFixed(2)
                    : "-"}
                </td>

                <td>
                  {detection.stoploss != null
                    ? detection.stoploss.toFixed(2)
                    : "-"}
                </td>

                <td>
                  {detection.target1 != null
                    ? detection.target1.toFixed(2)
                    : "-"}
                </td>

                <td>
                  {detection.target2 != null
                    ? detection.target2.toFixed(2)
                    : "-"}
                </td>

                <td>
                  {detection.risk_reward != null
                    ? detection.risk_reward.toFixed(2)
                    : "-"}
                </td>

                <td>
                  {detection.rsi != null
                    ? detection.rsi.toFixed(1)
                    : "-"}
                </td>

                <td>{detection.trend ?? "-"}</td>

                <td>{detection.volume_strength ?? "-"}</td>

                <td>
                  {detection.screenshot_url ? (
                    <a
                      className="badge"
                      href={detection.screenshot_url}
                      target="_blank"
                      rel="noreferrer"
                    >
                      View
                    </a>
                  ) : (
                    <span className="muted">
                      No Chart
                    </span>
                  )}
                </td>
              </tr>
            );
          })}
        </tbody>
      </table>
    </div>
  );
}
