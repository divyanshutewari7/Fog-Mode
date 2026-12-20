
import {
  ShieldCheck,
  AlertTriangle,
  Clock,
  XCircle
} from "lucide-react";

function RiskCard({ result }) {

  const config = {
    safe: {
      title: "Safe",
      description: "Your connection has a comfortable transfer buffer.",
      icon: ShieldCheck
    },

    careful: {
      title: "Not Sure",
      description: "The latest train information is outdated. Verify before travelling.",
      icon: Clock
    },

    unknown: {
      title: "Not Sure",
      description: "No fresh update is available. Please verify the train status.",
      icon: AlertTriangle
    },

    risk: {
      title: "At Risk",
      description: "Only a few minutes remain for your platform transfer.",
      icon: AlertTriangle
    },

    missed: {
      title: "Likely to Miss",
      description: "The connection buffer is exhausted. Consider the suggested alternative.",
      icon: XCircle
    }
  };

  // Read status from backend response.
  const rawStatus = String(
    result?.risk_level ??
    result?.status ??
    "unknown"
  ).toLowerCase();

  // Convert backend status into frontend status.
  const statusMap = {
    low: "safe",
    safe: "safe",

    medium: "careful",
    moderate: "careful",
    careful: "careful",

    high: "risk",
    critical: "risk",
    risk: "risk",

    missed: "missed",
    likely_to_miss: "missed",

    unknown: "unknown"
  };

  const status = statusMap[rawStatus] || "unknown";

  const current = config[status] || config.unknown;
  const Icon = current.icon;

  const message =
    result?.message ||
    result?.reason ||
    current.description;

  const spareTime =
    result?.spare_time ??
    result?.spareTime ??
    "--";

  const updateAge =
    result?.update_age ??
    result?.updateAge;

  return (
    <section className={`risk-card risk-${status}`}>

      <div className="risk-top">
        CONNECTION STATUS
        <span>● DEMO</span>
      </div>

      <div className="risk-icon">
        <Icon size={34} />
      </div>

      <h2>{current.title}</h2>

      <p>{message}</p>

      <div className="spare-time">
        <strong>{spareTime}</strong>
        <span>MINUTES BUFFER</span>
      </div>

      <div className="risk-foot">
        {updateAge !== undefined && updateAge !== null
          ? `Latest update: ${updateAge} minutes ago`
          : "Enter your journey to calculate risk."
        }
      </div>

    </section>
  );
}

export default RiskCard;
