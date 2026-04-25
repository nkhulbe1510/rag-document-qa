import { useState } from "react";
import axios from "axios";
import ReactMarkdown from "react-markdown";
import SourceCard from "./SourceCard";

function ChatPanel({ filename }) {
const [question, setQuestion] = useState("");
const [messages, setMessages] = useState([]);
const [loading, setLoading] = useState(false);

const handleAsk = async () => {
    if (!question.trim()) return;

    const userMessage = { role: "user", text: question };
    setMessages((prev) => [...prev, userMessage]);
    setQuestion("");
    setLoading(true);

      try {
        const response = await axios.post(
          "http://localhost:8000/api/v1/query",
          { question, top_k: 6 }
        );

        const botMessage = {
          role: "bot",
          text: response.data.answer,
          sources: response.data.sources,
          tokens: response.data.tokens_used,
        };

        setMessages((prev) => [...prev, botMessage]);
      } catch (err) {
        setMessages((prev) => [
          ...prev,
          { role: "bot", text: "Something went wrong. Please try again." },
        ]);
      } finally {
        setLoading(false);
      }
    };

    const handleKeyDown = (e) => {
      if (e.key === "Enter" && !e.shiftKey) {
        e.preventDefault();
        handleAsk();
      }
    };

return (
    <div className="chat-panel">
    <div className="messages">
          {messages.length === 0 && (
            <p className="placeholder">
              Ask anything about {filename}
            </p>
          )}

          {messages.map((msg, i) => (
            <div key={i} className={`message ${msg.role}`}>
              <ReactMarkdown>{msg.text}</ReactMarkdown>

              {msg.sources && (
                <div className="sources">
                  <p className="sources-label">Sources:</p>
                  {msg.sources.map((src, j) => (
                    <SourceCard key={j} source={src} />
                  ))}
                  <p className="tokens">Tokens used: {msg.tokens}</p>
                </div>
              )}
            </div>
          ))}

          {loading && (
            <div className="message bot">
              <p>Thinking...</p>
            </div>
          )}
        </div>

        <div className="input-row">
          <textarea
            value={question}
            onChange={(e) => setQuestion(e.target.value)}
            onKeyDown={handleKeyDown}
            placeholder="Ask a question... (Enter to send)"
            rows={2}
          />
          <button onClick={handleAsk} disabled={loading || !question.trim()}>
            Ask
          </button>
        </div>
      </div>
    );
  }

  export default ChatPanel;