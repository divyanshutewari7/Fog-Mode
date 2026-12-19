import { useEffect, useState } from "react";
import { TrainFront, MapPin, Calendar, Clock, RefreshCw } from "lucide-react";

function MyTrip() {
  const [trips, setTrips] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  const fetchTrips = async () => {
    try {
      setLoading(true);
      setError("");

      const API_URL =
        import.meta.env.VITE_API_URL || "http://localhost:5000";

      const response = await fetch(`${API_URL}/api/trips`);

      if (!response.ok) {
        throw new Error("Failed to fetch saved journeys");
      }

      const data = await response.json();

      setTrips(Array.isArray(data) ? data : data.trips || []);
    } catch (err) {
      setError(err.message || "Something went wrong");
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchTrips();
  }, []);

  return (
    <section className="panel empty-page">

      <div className="heading-icon">
        <TrainFront size={25} />
      </div>

      <h2>My Journeys</h2>

      <p>Your saved train connections and journeys.</p>

      {loading && (
        <p>Loading your journeys...</p>
      )}

      {error && (
        <div>
          <p style={{ color: "red" }}>{error}</p>
          <button onClick={fetchTrips}>
            <RefreshCw size={15} /> Retry
          </button>
        </div>
      )}

      {!loading && !error && trips.length === 0 && (
        <div className="journey-empty">
          <TrainFront size={40} />
          <h3>No Saved Journeys</h3>
          <p>
            You haven't saved any train connections yet.
            Your saved journeys will appear here.
          </p>
        </div>
      )}

      {!loading && !error && trips.length > 0 && (
        <div className="journey-list">

          {trips.map((trip, index) => (
            <div className="journey-card" key={trip._id || trip.id || index}>

              <h3>
                {trip.trainName || trip.train_name || "Train Journey"}
              </h3>

              <p>
                Train No: {trip.trainNumber || trip.train_number || "N/A"}
              </p>

              <div>
                <MapPin size={16} />
                {trip.source || trip.from || "N/A"}
                {" → "}
                {trip.destination || trip.to || "N/A"}
              </div>

              <p>
                <Calendar size={16} />
                {" "}
                {trip.date
                  ? new Date(trip.date).toLocaleDateString()
                  : "Date not available"}
              </p>

              <p>
                <Clock size={16} />
                {" "}
                {trip.departure || trip.departureTime || "Time not available"}
              </p>

            </div>
          ))}

        </div>
      )}

    </section>
  );
}

export default MyTrip;
