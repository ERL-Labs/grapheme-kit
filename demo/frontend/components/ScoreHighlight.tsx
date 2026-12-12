"use client";

import type { MetricRow } from "@/lib/types";

function fmt(v: number): string {
  return Number.isInteger(v) ? String(v) : v.toFixed(2);
}

/** Number of Unicode code points in a string (not UTF-16 units). */
function codepointCount(s: string): number {
  return Array.from(s).length;
}

type Card = { title: string; value: string; detail: string; strong: boolean };

/**
 * Summary cards that show what the grapheme unit changes for this input:
 *  1. the headline grapheme chrF, with standard chrF beside it;
 *  2. the edit distance in graphemes vs in code points for the same mistakes;
 *  3. how many reference graphemes are built from several code points, i.e.
 *     the characters a code-point metric splits apart (needs `graphemes`).
 */
export function ScoreHighlight({
  rows,
  graphemes,
}: {
  rows: MetricRow[];
  graphemes?: string[];
}) {
  const pick = (key: string) => rows.find((r) => r.key === key);
  const cards: Card[] = [];

  const g = pick("grapheme_chrf");
  const cp = pick("std_chrf");
  if (g) {
    cards.push({
      title: "chrF (grapheme)",
      value: fmt(g.value),
      detail: cp ? `unicode-point chrF: ${fmt(cp.value)}` : "",
      strong: true,
    });
  }

  const gLev = pick("grapheme_levenshtein");
  const cpLev = pick("codepoint_levenshtein");
  if (gLev && cpLev) {
    const mean = gLev.label.includes("mean");
    cards.push({
      title: mean ? "Edit distance (mean)" : "Edit distance",
      value: `${fmt(gLev.value)}`,
      detail: `in graphemes · ${fmt(cpLev.value)} in unicode points`,
      strong: false,
    });
  }

  if (graphemes) {
    const visible = graphemes.filter((x) => x.trim() !== "");
    const multi = visible.filter((x) => codepointCount(x) > 1).length;
    if (visible.length > 0) {
      cards.push({
        title: "Multi-code-point",
        value: `${Math.round((multi / visible.length) * 100)}%`,
        detail: `${multi} of ${visible.length} reference graphemes`,
        strong: false,
      });
    }
  }

  const cols = cards.length >= 3 ? "sm:grid-cols-3" : cards.length === 2 ? "sm:grid-cols-2" : "";

  return (
    <div className={"grid grid-cols-1 gap-3 " + cols}>
      {cards.map(({ title, value, detail, strong }) => (
        <div
          key={title}
          className={
            "rounded-lg border p-4 " +
            (strong
              ? "border-emerald-300 bg-emerald-50 dark:border-emerald-800 dark:bg-emerald-950"
              : "border-slate-200 bg-white dark:border-slate-700 dark:bg-slate-900")
          }
        >
          <div className="text-xs uppercase tracking-wide text-slate-500 dark:text-slate-400">
            {title}
          </div>
          <div className="mt-1 font-mono text-3xl font-semibold tabular-nums text-ink">
            {value}
          </div>
          {detail && (
            <div className="mt-1 text-xs text-slate-500 dark:text-slate-400">{detail}</div>
          )}
        </div>
      ))}
    </div>
  );
}
