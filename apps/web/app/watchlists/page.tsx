export default function WatchlistsPage() {
  return (
    <div className="grid">
      <header>
        <h1>Watchlists</h1>
        <p className="muted">
          Create custom universes and scan them alongside NIFTY 50, NIFTY 100,
          and NIFTY 500 presets.
        </p>
      </header>
      <section className="panel">
        <div className="toolbar">
          <input className="input" placeholder="Watchlist name" />
          <input className="input" placeholder="RELIANCE,TCS,INFY" />
          <button className="button">Create</button>
        </div>
      </section>
    </div>
  );
}
