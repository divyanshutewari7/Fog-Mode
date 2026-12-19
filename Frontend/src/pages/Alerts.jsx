
import { useState, useEffect } from "react";
import {
  Bell,
  AlertTriangle,
  Info,
  CheckCircle,
  Clock,
  Trash2,
  CheckCheck,
  RefreshCw
} from "lucide-react";

function Alerts() {
  const [alerts, setAlerts] = useState([]);
  const [filter, setFilter] = useState("all");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  // Fetch alerts from backend
  const fetchAlerts = async () => {
    setLoading(true);
    setError("");

    try {
      const response = await fetch("http://localhost:5000/api/alerts");

      if (!response.ok) {
        throw new Error("Failed to fetch alerts");
      }

      const data = await response.json();
      setAlerts(Array.isArray(data) ? data : data.alerts || []);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchAlerts();
  }, []);

  // Mark alert as read
  const markAsRead = (id) => {
    setAlerts((prev) =>
      prev.map((alert) =>
        alert.id === id ? { ...alert, read: true } : alert
      )
    );
  };

  // Mark all alerts as read
  const markAllRead = () => {
    setAlerts((prev) =>
      prev.map((alert) => ({ ...alert, read: true }))
    );
  };

  // Delete alert
  const deleteAlert = (id) => {
    setAlerts((prev) =>
      prev.filter((alert) => alert.id !== id)
    );
  };

  const unreadCount = alerts.filter(
    (alert) => !alert.read
  ).length;

  const filteredAlerts = alerts.filter((alert) => {
    if (filter === "unread") return !alert.read;
    if (filter === "read") return alert.read;
    return true;
  });

  const getIcon = (type) => {
    switch (type?.toLowerCase()) {
      case "danger":
      case "error":
        return <AlertTriangle size={22} />;

      case "warning":
        return <AlertTriangle size={22} />;

      case "success":
        return <CheckCircle size={22} />;

      default:
        return <Info size={22} />;
    }
  };

  return (
    <section className="panel alerts-page">

      <div className="alerts-header">
        <div>
          <h2>
            <Bell size={25} /> Travel Alerts
          </h2>
          <p>
            Stay updated with train delays and connection warnings.
          </p>
        </div>

        <div className="alert-count">
          {unreadCount} Unread
        </div>
      </div>

      <div className="alerts-actions">
        <select
          value={filter}
          onChange={(e) => setFilter(e.target.value)}
        >
          <option value="all">All Alerts</option>
          <option value="unread">Unread</option>
          <option value="read">Read</option>
        </select>

        <button onClick={markAllRead}>
          <CheckCheck size={17} />
          Mark All Read
        </button>

        <button onClick={fetchAlerts} disabled={loading}>
          <RefreshCw size={17} />
          Refresh
        </button>
      </div>

      {error && (
        <div className="alert-error">
          {error}
        </div>
      )}

      {loading ? (
        <div className="empty-alerts">
          Loading alerts...
        </div>
      ) : filteredAlerts.length === 0 ? (
        <div className="empty-alerts">
          <CheckCircle size={42} />
          <h3>No Alerts Found</h3>
          <p>
            You are all caught up! New train updates will appear here.
          </p>
        </div>
      ) : (
        <div className="alerts-list">
          {filteredAlerts.map((alert) => (
            <div
              className={`alert-card ${alert.read ? "read" : "unread"} ${alert.type || "info"}`}
              key={alert.id}
            >
              <div className="alert-icon">
                {getIcon(alert.type)}
              </div>

              <div className="alert-content">
                <h3>{alert.title || "Travel Update"}</h3>

                <p>
                  {alert.message || alert.description}
                </p>

                <span className="alert-time">
                  <Clock size={14} />
                  {alert.createdAt
                    ? new Date(alert.createdAt).toLocaleString()
                    : "Recently"}
                </span>
              </div>

              <div className="alert-buttons">
                {!alert.read && (
                  <button
                    title="Mark as read"
                    onClick={() => markAsRead(alert.id)}
                  >
                    <CheckCheck size={18} />
                  </button>
                )}

                <button
                  title="Delete alert"
                  onClick={() => deleteAlert(alert.id)}
                >
                  <Trash2 size={18} />
                </button>
              </div>
            </div>
          ))}
        </div>
      )}

    </section>
  );
}

export default Alerts;

