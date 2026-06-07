import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = { title: "Trading Pattern Scanner", description: "AI-ready market pattern scanner for NSE and BSE equities" };
const links = ["dashboard", "scanner", "patterns", "alerts", "watchlists", "settings"];

export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return <html lang="en"><body><div className="shell"><aside className="sidebar"><div className="brand">PatternScanner AI</div><nav className="nav">{links.map((link) => <a key={link} href={`/${link}`}>{link[0].toUpperCase() + link.slice(1)}</a>)}</nav></aside><main className="main">{children}</main></div></body></html>;
}
