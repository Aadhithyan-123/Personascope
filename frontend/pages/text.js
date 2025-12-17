import { useState } from "react";
import axios from "axios";

export default function TextAnalysis() {
  const [text, setText] = useState("");
  const [result, setResult] = useState("");

  const analyzeText = async () => {
    const res = await axios.post("http://127.0.0.1:10000/analyze_text", { text });
    setResult(res.data);
  };

  return (
    <div className="container">
      <h1 className="title">📜 Text Analysis</h1>
      <textarea className="input" onChange={(e) => setText(e.target.value)} placeholder="Enter text..." />
      <button className="btn" onClick={analyzeText}>Analyze</button>
      {result && <p className="result">{JSON.stringify(result)}</p>}
    </div>
  );
}