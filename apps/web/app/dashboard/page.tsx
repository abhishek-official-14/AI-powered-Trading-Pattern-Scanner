import { PatternChart } from "@/components/charts/PatternChart";
import { StatsCards } from "@/components/dashboard/StatsCards";
import styles from "./style.module.css";

export default function DashboardPage() {
  const stats = { totalScans: 12840, activePatterns: 42, breakoutsToday: 9, highConfidence: 16 };

  return (
    <div className="grid">
      <header className={styles.hero}>
        <span className="badge">Live NSE/BSE scanner</span>
        <h1>AI-ready chart pattern intelligence</h1>
        <p className="muted">
          Scan Indian equity universes, validate breakouts, confirm volume, and generate annotated screenshots automatically.
        </p>
      </header>
      <StatsCards stats={stats} />
      <PatternChart />
      <section className="panel">
        <h2>Recent Alerts</h2>
        <p className="muted">High-confidence breakouts and volume spikes stream here through WebSocket updates.</p>
      </section>
    </div>
  );
}
