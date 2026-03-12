import { useState } from "react";
import axios from "axios";
import "./App.css";

function App() {
  const [question, setQuestion] = useState("");
  const [messages, setMessages] = useState([]);
  const [loading, setLoading] = useState(false);

  const askAI = async () => {
    if (!question.trim()) return;

    const userMessage = {
      role: "user",
      content: question,
    };

    setMessages((prev) => [...prev, userMessage]);
    setQuestion("");
    setLoading(true);

    try {
      const res = await axios.post("http://127.0.0.1:8000/ask", {
        question: userMessage.content,
      });

      const aiMessage = {
        role: "assistant",
        content: res.data.answer,
      };

      setMessages((prev) => [...prev, aiMessage]);
    } catch (err) {
      console.error(err);

      setMessages((prev) => [
        ...prev,
        {
          role: "assistant",
          content: "Something went wrong. Please try again.",
        },
      ]);
    } finally {
      setLoading(false);
    }
  };

  const handleKeyDown = (e) => {
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault();
      askAI();
    }
  };

  return (
    <div className="app-container">
      <div className="chat-card">
        <h1>CS AI Tutor</h1>

        <div className="chat-window">
          {messages.map((msg, index) => (
            <div
              key={index}
              className={
                msg.role === "user" ? "message user" : "message assistant"
              }
            >
              {msg.content}
            </div>
          ))}

          {loading && (
            <div className="message assistant">Thinking...</div>
          )}
        </div>

        <div className="input-area">
          <textarea
            value={question}
            onChange={(e) => setQuestion(e.target.value)}
            onKeyDown={handleKeyDown}
            placeholder="Ask a computer science question..."
          />

          <button onClick={askAI} disabled={loading}>
            Send
          </button>
        </div>
      </div>
    </div>
  );
}

export default App;