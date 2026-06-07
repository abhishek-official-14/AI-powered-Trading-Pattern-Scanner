import type { ScannerStats } from "@/types/scanner";
const labels: Array<[keyof ScannerStats, string]> = [["totalScans", "Total Scans"], ["activePatterns", "Active Patterns"], ["breakoutsToday", "Breakouts Today"], ["highConfidence", "High Confidence"]];
export function StatsCards({ stats }: { stats: ScannerStats }) { return <section className="grid cards">{labels.map(([key,label]) => <div className="card" key={key}><p className="muted">{label}</p><h2>{stats[key].toLocaleString()}</h2></div>)}</section>; }
