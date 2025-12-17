import { useState } from "react";
import axios from "axios";

export default function ImageAnalysis() {
  const [file, setFile] = useState(null);
  const [result, setResult] = useState("");

  const uploadImage = async () => {
    const formData = new FormData();
    formData.append("image", file);
    const res = await axios.post("http://127.0.0.1:10000/analyze_image", formData);
    setResult(res.data);
  };

  return (
    <div className="container">
      <h1 className="title">📷 Image Analysis</h1>
      <input type="file" onChange={(e) => setFile(e.target.files[0])} />
      <button className="btn" onClick={uploadImage}>Analyze</button>
      {result && <p className="result">{JSON.stringify(result)}</p>}
    </div>
  );
}