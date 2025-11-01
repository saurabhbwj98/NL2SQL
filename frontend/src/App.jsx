import React, { useState } from "react";
import QueryBox from "./components/QueryBox";
import ResultTable from "./components/ResultTable";
import { runQuery } from "./services/api";

export default function App() {
  const [rows, setRows] = useState([]);
  const [sql, setSql] = useState("");
  const [loading, setLoading] = useState(false);

  async function handleRun(prompt) {
    setLoading(true);
    try {
      const res = await runQuery(prompt);
      setSql(res.sql);
      setRows(res.rows || []);
    } catch (e) {
      alert(e.message || "Error");
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="p-6 max-w-4xl mx-auto">
      <h1 className="text-2xl font-bold mb-4">NL → SQL Assistant</h1>
      <QueryBox onRun={handleRun} loading={loading} />
      {sql && (
        <div className="mt-4 p-3 bg-gray-100 rounded">
          <strong>Generated SQL:</strong>
          <pre>{sql}</pre>
        </div>
      )}
      <ResultTable rows={rows} />
    </div>
  );
}
