import { useState } from "react";
import UploadPanel from "./components/UploadPanel";
import ChatPanel from "./components/ChatPanel";
import "./App.css";

function App() {
  const [documentLoaded, setDocumentLoaded] = useState(false);
  const [filename, setFilename] = useState("");

  return (
    <div className="app">
      <header className="header">
        <h1>RAG Document Q&A</h1>
        {documentLoaded && (
          <span className="doc-badge">📄 {filename}</span>
        )}
      </header>

      <main className="main">
        {!documentLoaded ? (
          <UploadPanel
            onUploadSuccess={(name) => {
              setFilename(name);
              setDocumentLoaded(true);
            }}
          />
        ) : (
          <ChatPanel filename={filename} />
        )}
      </main>
    </div>
  );
}

export default App;