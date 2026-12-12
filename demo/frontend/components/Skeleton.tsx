"use client";

// Pulsing placeholders shown while a request to the library is in flight.
// Each one mirrors the shape of the real block it stands in for, so the
// layout does not jump when the result arrives.

const CHIP_WIDTHS = ["w-8", "w-10", "w-7", "w-12", "w-9", "w-6", "w-11", "w-8", "w-10", "w-7", "w-9", "w-12"];

function Bar({ className = "" }: { className?: string }) {
  return <div className={"rounded bg-slate-200 dark:bg-slate-700 " + className} />;
}

export function SkeletonCards({ count, className = "" }: { count: number; className?: string }) {
  return (
    <div role="status" aria-label="Loading" className={"grid animate-pulse gap-3 " + className}>
      {Array.from({ length: count }, (_, i) => (
        <div
          key={i}
          className="rounded-lg border border-slate-200 bg-white p-4 dark:border-slate-700 dark:bg-slate-900"
        >
          <Bar className="h-3 w-24" />
          <Bar className="mt-3 h-8 w-20" />
          <Bar className="mt-2 h-3 w-32" />
        </div>
      ))}
    </div>
  );
}

export function SkeletonSection({ chips = 10, block = false }: { chips?: number; block?: boolean }) {
  return (
    <div
      role="status"
      aria-label="Loading"
      className="animate-pulse rounded-lg border border-slate-200 p-4 dark:border-slate-700"
    >
      <div className="mb-3 flex items-center justify-between">
        <Bar className="h-4 w-40" />
        <Bar className="h-3 w-16" />
      </div>
      {block && <Bar className="mb-4 h-14 w-full rounded-lg" />}
      <div className="flex flex-wrap gap-1.5">
        {Array.from({ length: chips }, (_, i) => (
          <Bar key={i} className={"h-8 " + CHIP_WIDTHS[i % CHIP_WIDTHS.length]} />
        ))}
      </div>
    </div>
  );
}

export function SkeletonTable({ rows = 6 }: { rows?: number }) {
  return (
    <div
      role="status"
      aria-label="Loading"
      className="animate-pulse overflow-hidden rounded-lg border border-slate-200 dark:border-slate-700"
    >
      <div className="flex justify-between bg-slate-50 px-4 py-3 dark:bg-slate-800">
        <Bar className="h-3 w-16" />
        <Bar className="h-3 w-12" />
      </div>
      <div className="divide-y divide-slate-100 dark:divide-slate-800">
        {Array.from({ length: rows }, (_, i) => (
          <div key={i} className="flex items-center justify-between px-4 py-3">
            <Bar className={"h-4 " + (i % 2 ? "w-28" : "w-36")} />
            <Bar className="h-4 w-16" />
          </div>
        ))}
      </div>
    </div>
  );
}
