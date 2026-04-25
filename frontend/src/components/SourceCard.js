function SourceCard({ source }) {
    return (
      <div className="source-card">
        <span className="source-label">
          📄 {source.filename} — Page {source.page_number}
        </span>
        <p className="source-text">{source.text}</p>
      </div>
    );
  }

  export default SourceCard;