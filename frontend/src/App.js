import { useState } from "react";

function App() {
  const [text, setText] = useState("");
  const [question, setQuestion] = useState("");
  const [answer, setAnswer] = useState("");

  const upload = async () => {
    await fetch("http://backend:8000/upload?text=" + encodeURIComponent(text), {
      method: "POST",
    });
    alert("Uploaded!");
  };

  const ask = async () => {
    const res = await fetch("http://backend:8000/query", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({ question }),
    });
    const data = await res.json();
    setAnswer(data.answer);
  };

  return (
    <div style={{ padding: 40 }}>
      <h1>⚡ FlashRAG (Endee Integrated)</h1>
      <textarea onChange={(e)=>setText(e.target.value)} />
      <br/>
      <button onClick={upload}>Upload</button>
      <br/><br/>
      <input onChange={(e)=>setQuestion(e.target.value)} />
      <button onClick={ask}>Ask</button>
      <h3>{answer}</h3>
    </div>
  );
}

export default App;
