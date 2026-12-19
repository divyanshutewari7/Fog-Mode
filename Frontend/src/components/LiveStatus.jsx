
import {
  TrainFront,
  Clock,
  MapPin,
  RefreshCw,
  AlertTriangle,
  CheckCircle2,
  AlertCircle
} from "lucide-react";

function getRiskIcon(risk) {
  switch (risk) {
    case "LOW":
      return <CheckCircle2 size={18} />;

    case "MEDIUM":
    case "HIGH":
      return <AlertTriangle size={18} />;

    case "MISSED":
    case "UNCERTAIN":
      return <AlertCircle size={18} />;

    default:
      return <Clock size={18} />;
  }
}

function LiveStatus({ result, checking, lastChecked, onCheck }) {
  if (!result) {
    return (
      <section className="panel live-status-panel">
        <div className="panel-heading">
          <div className="heading-icon dark">
            <TrainFront size={19} />
          </div>
          <div>
            <h3>Live Connection Status</h3>
            <p>Connection monitoring dashboard</p>
          </div>
        </div>

        <div className="empty-status">
          <TrainFront size={32} />
          <p>Waiting for your journey details.</p>
          <span>Create a journey to see its connection status.</span>
        </div>
      </section>
    );
  }

  const risk = result.risk || "UNCERTAIN";
  const buffer = result.spareTime;
  const bufferAvailable = typeof buffer === "number";

  return (
    <section className="panel live-status-panel">
      <div className="panel-heading">
        <div className="heading-icon dark">
          <TrainFront size={19} />
        </div>

        <div>
          <h3>Live Connection Status</h3>
          <p>Backend-powered connection analysis</p>
        </div>

        <button
          className="refresh-check"
          onClick={onCheck}
          disabled={checking}
          type="button"
        >
          <RefreshCw
            size={14}
            className={checking ? "spin" : ""}
          />
          {checking ? "Checking..." : "Refresh"}
        </button>
      </div>

      <div className={`live-badge risk-${risk.toLowerCase()}`}>
        <span className="live-dot" />
        {getRiskIcon(risk)}
        <strong>{risk}</strong>
        <span>Connection risk</span>
      </div>

      <div className="live-train-grid">
        <div className="live-train-card">
          <div className="live-train-icon">
            <TrainFront size={23} />
          </div>

          <div>
            <span className="live-label">FIRST TRAIN</span>
            <h3>{result.train1?.number || "N/A"}</h3>
            <p>{result.train1?.name || "Train information unavailable"}</p>
            <span className="late-badge">
              {result.train1?.delay ?? "N/A"} min delayed
            </span>
          </div>
        </div>

        <div className="live-train-card">
          <div className="live-train-icon">
            <TrainFront size={23} />
          </div>

          <div>
            <span className="live-label">SECOND TRAIN</span>
            <h3>{result.train2?.number || "N/A"}</h3>
            <p>{result.train2?.name || "Train information unavailable"}</p>
            <span className="late-badge">
              {result.train2?.delay ?? "N/A"} min delayed
            </span>
          </div>
        </div>
      </div>

      <div className="live-metrics">
        <div className="live-metric">
          <Clock size={17} />
          <span>Transfer time</span>
          <strong>
            {result.transferTime ?? "N/A"}
            {result.transferTime != null ? " min" : ""}
          </strong>
        </div>

        <div className="live-metric">
          <RefreshCw size={17} />
          <span>Remaining buffer</span>
          <strong>
            {bufferAvailable ? `${buffer} min` : "Unavailable"}
          </strong>
        </div>

        <div className="live-metric">
          <Clock size={17} />
          <span>Oldest update age</span>
          <strong>
            {typeof result.updateAge === "number"
              ? `${result.updateAge.toFixed(1)} min`
              : "Unknown"}
          </strong>
        </div>
      </div>

      <div className="live-station">
        <MapPin size={18} />
        <div>
          <span className="live-label">INTERCHANGE STATION</span>
          <strong>{result.station || "N/A"}</strong>
        </div>
      </div>

      <div className="live-analysis">
        <strong>Connection assessment</strong>
        <p>{result.reason || "No additional analysis available."}</p>

        {result.recommendation && (
          <p className="live-recommendation">
            <strong>Recommendation:</strong>{" "}
            {result.recommendation}
          </p>
        )}
      </div>

      <div className="live-footer">
        <span>
          <span className="live-dot" />
          Demo data / backend analysis
        </span>

        <span>
          Last checked: {lastChecked || "Not checked yet"}
        </span>
      </div>
    </section>
  );
}

export default LiveStatus;
