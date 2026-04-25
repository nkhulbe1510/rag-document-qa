import { useState } from "react";
import axios from "axios";

  function UploadPanel({ onUploadSuccess }) {
    const [file, setFile] = useState(null);
    const [loading, setLoading] = useState(false);
    const [error, setError] = useState("");

    const handleUpload = async () => {
        if (!file) return;
  
        const formData = new FormData();
        formData.append("file", file);
  
        setLoading(true);
        setError("");
  
        try {
          const response = await axios.post(
            "http://localhost:8000/api/v1/ingest",
            formData,
            { headers: { "Content-Type": "multipart/form-data" } }
          );
          console.log("Upload response:", response.data);
          onUploadSuccess(file.name);
        } catch (err) {
          console.error("Upload error:", err);
          setError("Upload failed. Make sure the backend is running.");
        } finally {
          setLoading(false);
        }
    };

    return (
      <div className="upload-panel">
        <h2>Upload a PDF to get started</h2>
        <input
          type="file"
          accept=".pdf"
          onChange={(e) => setFile(e.target.files[0])}
        />
        <button onClick={handleUpload} disabled={!file || loading}>
          {loading ? "Uploading..." : "Upload PDF"}
        </button>
        {error && <p className="error">{error}</p>}
      </div>
    );
  }

  export default UploadPanel;