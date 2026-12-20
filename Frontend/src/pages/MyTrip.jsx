
import { useEffect, useState, useCallback } from "react";

import {
  TrainFront,
  MapPin,
  Calendar,
  Clock,
  RefreshCw
} from "lucide-react";

import AlternateTrains from "../components/AlternateTrains";

const API_BASE =
  import.meta.env.VITE_API_BASE_URL || "http://127.0.0.1:8000";


function MyTrip() {

  const [trips, setTrips] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  const fetchTrips = useCallback(async () => {

    try {
      setLoading(true);
      setError("");

      const response = await fetch(`${API_BASE}/api/trips`);

      const data = await response.json();

      if (!response.ok) {
        throw new Error(
          data.detail || data.error || "Failed to fetch saved journeys"
        );
      }

      const tripList = Array.isArray(data)
        ? data
        : data.trips || [];

      setTrips(tripList);

    } catch (err) {

      setError(err.message || "Something went wrong");

    } finally {

      setLoading(false);

    }

  }, []);


  useEffect(() => {
    fetchTrips();
  }, [fetchTrips]);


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

          <p style={{ color: "red" }}>
            {error}
          </p>

          <button onClick={fetchTrips}>
            <RefreshCw size={15} />
            Retry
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

          {trips.map((trip, index) => {

            const analysis =
              trip.latest_analysis ||
              trip.connection_analysis ||
              {};

            const alternatives =
              analysis.alternative_trains ||
              trip.alternative_trains ||
              [];

            const risk =
              analysis.risk_level ||
              trip.last_risk ||
              "Not checked";

            return (

              <div
                className="journey-card"
                key={trip.id || trip.trip_id || index}
              >

                <h3>
                  {trip.first_train} → {trip.second_train}
                </h3>


                <p>
                  <MapPin size={16} />
                  Interchange: {trip.interchange_station || "N/A"}
                </p>


                <p>
                  <Clock size={16} />
                  Transfer time: {trip.transfer_minutes ?? "N/A"} minutes
                </p>


                <p>
                  <Calendar size={16} />

                  {trip.created_at
                    ? new Date(trip.created_at).toLocaleString()
                    : "Date not available"}
                </p>


                <p>
                  Connection Risk:{" "}
                  <strong>{risk}</strong>
                </p>


                <p>
                  Status:{" "}
                  <strong>
                    {trip.status === "ACTIVE"
                      ? "Monitoring Active"
                      : "Inactive"}
                  </strong>
                </p>


                <AlternateTrains
                  trains={alternatives}
                />

              </div>

            );

          })}

        </div>

      )}

    </section>

  );

}

export default MyTrip;
