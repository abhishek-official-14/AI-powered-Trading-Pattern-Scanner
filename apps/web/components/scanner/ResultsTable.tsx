import { confidenceColor } from "@/lib/utils";
import type { PatternDetection } from "@/types/scanner";

export function ResultsTable({ detections }: { detections: PatternDetection[] }) {
  return (
    <div className="panel table-wrap">
      <table className="table">
        <thead>
          <tr>
            <th>Stock</th>
            <th>Pattern</th>
            <th>Timeframe</th>
            <th>Confidence</th>
            <th>Breakout</th>
            <th>Volume</th>
            <th>Chart</th>
          </tr>
        </thead>
        <tbody>
          {detections.map((detection, index) => (
            <tr key={`${detection.symbol}-${detection.pattern}-${index}`}>
              <td>{detection.symbol}</td>
              <td>{detection.pattern}</td>
              <td>{detection.timeframe}</td>
              <td style={{ color: confidenceColor(detection.confidence) }}>{detection.confidence.toFixed(0)}%</td>
              <td className={detection.breakout ? "accent" : "muted"}>{detection.breakout ? "Confirmed" : "Building"}</td>
              <td>{detection.volume_confirmation ? "Spike" : "Normal"}</td>
              <td>
                {detection.screenshot_url ? (
                  <a className="badge" href={detection.screenshot_url}>
                    Open
                  </a>
                ) : (
                  <span className="muted">Queued</span>
                )}
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
