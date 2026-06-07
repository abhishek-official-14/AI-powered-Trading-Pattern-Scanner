import { clsx, type ClassValue } from "clsx";
import { twMerge } from "tailwind-merge";

export function cn(...inputs: ClassValue[]) {
  return twMerge(clsx(inputs));
}

export function confidenceColor(score: number) {
  if (score >= 85) return "var(--accent)";
  if (score >= 70) return "#F59E0B";
  return "#94A3B8";
}
