import { useState } from "react";
import axios from "axios";

export default function AiTwin() {
  const [message, setMessage] = useState("");
  const [response, setResponse] = useState("");

  const chatWithAiTwin = async () => {
    const res = await axios.post("http://127.0.0.1:10000/ai_twin", { message });
    setResponse(res.data.response);
  };

  return (
    <div className="container">
      <h1 className="title">🤖 AI Twin Chat</h1>
      <textarea className="input" onChange={(e) => setMessage(e.target.value)} placeholder="Type your message..." />
      <button className="btn" onClick={chatWithAiTwin}>Chat</button>
      {response && <p className="result">{response}</p>}
    </div>
  );
}