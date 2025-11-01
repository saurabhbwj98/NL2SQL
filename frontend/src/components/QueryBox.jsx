import React, { useState } from "react";

export default function QueryBox({ onRun, loading }) {
  const [text, setText] = useState("Show top 5 customers by total order value");

  return (
    <div>
      <textarea
        value={text}
        onChange={(e) => setText(e.target.value)}
        rows={3}
        className="w-full p-2 border rounded"
      />
      <div className="mt-2">
        <button
          onClick={() => onRun(text)}
          disabled={loading}
          className="px-4 py-2 bg-blue-600 text-white rounded"
        >
          {loading ? "Running..." : "Run Query"}
        </button>
      </div>
    </div>
  );
}
