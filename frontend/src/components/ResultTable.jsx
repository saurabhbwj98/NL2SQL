import React from "react";

export default function ResultTable({ rows }) {
  if (!rows || rows.length === 0)
    return <div className="mt-4 text-gray-600">No results</div>;
  const cols = Object.keys(rows[0]);
  return (
    <div className="mt-4 overflow-auto">
      <table className="min-w-full border-collapse">
        <thead>
          <tr>
            {cols.map((c) => (
              <th key={c} className="border px-2 py-1 text-left">
                {c}
              </th>
            ))}
          </tr>
        </thead>
        <tbody>
          {rows.map((r, i) => (
            <tr key={i} className={i % 2 ? "bg-gray-50" : ""}>
              {cols.map((c) => (
                <td key={c} className="border px-2 py-1">
                  {String(r[c])}
                </td>
              ))}
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
