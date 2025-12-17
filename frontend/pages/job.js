import { useState } from "react";
import axios from "axios";

export default function JobPrediction() {
  const [skills, setSkills] = useState("");
  const [result, setResult] = useState("");

  const predictJob = async () => {
    const res = await axios.post("http://127.0.0.1:10000/predict_job", { skills });
    setResult(res.data);
  };

  return (
    <div className="container">
      <h1 className="title">💼 Job Prediction</h1>
      <input className="input" placeholder="Enter skills..." onChange={(e) => setSkills(e.target.value)} />
      <button className="btn" onClick={predictJob}>Predict</button>
      {result && <p className="result">{JSON.stringify(result)}</p>}
    </div>
  );
}