
import { useCallback, useEffect, useRef, useState } from "react";
import {
  RefreshCw,
  Wifi,
  WifiOff
} from "lucide-react";

import HeroBanner from "../components/HeroBanner";
import TripForm from "../components/TripFrom";
import RiskCard from "../components/RiskCard";
import ConnectionTimeline from "../components/ConnectionTimeline";
import AlternateTrains from "../components/AlternateTrains";
import LiveStatus from "../components/LiveStatus";

import { api } from "../Services/api";


function Home() {
  const [result, setResult] = useState(null);
  const [alternatives, setAlternatives] = useState([]);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);
  const [checking, setChecking] = useState(false);
  const [tripId, setTripId] = useState(null);
  const [apiOnline, setApiOnline] = useState(false);
  const [lastChecked, setLastChecked] = useState(null);

  const requestInProgress = useRef(false);


  // Convert current backend response into frontend format.
  const mapAnalysis = useCallback((analysis, previous = {}) => {
    const risk = analysis?.risk_level || "UNCERTAIN";

    return {
      ...previous,

      transferTime:
        analysis?.transfer_minutes ??
        previous.transferTime ??
        null,

      spareTime:
        analysis?.buffer_minutes ??
        null,

      updateAge:
        analysis?.oldest_update_age_minutes ??
        null,

      risk,
      status: risk,

      reason:
        analysis?.message ||
        "No additional information available.",

      recommendation:
        analysis?.recommendation || "",

      riskScore:
        analysis?.risk_score ?? null,

      calculationType:
        analysis?.calculation_type || "UNKNOWN"
    };
  }, []);


  // Map create-trip and check-trip API responses.
  const applyResponse = useCallback((data) => {
    if (
      !data?.first_train ||
      !data?.second_train ||
      !data?.connection_analysis
    ) {
      throw new Error("Invalid response received from backend.");
    }

    const first = data.first_train;
    const second = data.second_train;
    const trip = data.trip || {};

    const analysis = data.connection_analysis;

    const nextResult = mapAnalysis(analysis, {
      train1: {
        number: first.train_number,
        name: first.train_name,
        delay: first.delay_minutes
      },

      train2: {
        number: second.train_number,
        name: second.train_name,
        delay: second.delay_minutes
      },

      station:
        trip.interchange_station ||
        trip.station ||
        result?.station ||
        "N/A",

      arrivalTime: "N/A",

      departureTime:
        second.scheduled_departure ||
        second.departure_time ||
        "N/A",

      scenario: "DEMO",
      interval: 1
    });

    setResult(nextResult);

    const newTripId =
      trip.id ||
      trip.trip_id ||
      data.trip_id;

    if (newTripId) {
      setTripId(newTripId);
    }

    // No alternative-train API is currently implemented.
    setAlternatives([]);

    setLastChecked(
      new Date().toLocaleTimeString()
    );

  }, [mapAnalysis, result?.station]);


  // Create a new trip.
  const createTrip = async (form) => {
    if (requestInProgress.current) return;

    requestInProgress.current = true;

    setLoading(true);
    setError("");

    try {
      const data = await api.createTrip({
        first_train: String(form.train1),
        second_train: String(form.train2),

        interchange_station: form.station,

        transfer_minutes: Number(form.transferTime),

        email: form.email || null
      });

      applyResponse(data);

    } catch (e) {
      setError(
        e.message ||
        "Unable to create journey. Check backend connection."
      );

    } finally {
      requestInProgress.current = false;
      setLoading(false);
    }
  };


  // Manually check current journey.
  const checkNow = useCallback(async () => {
    if (!tripId || requestInProgress.current) return;

    requestInProgress.current = true;
    setChecking(true);

    try {
      const data = await api.checkTrip(tripId);

      applyResponse(data);
      setError("");

    } catch (e) {
      setError(
        e.message || "Unable to check journey."
      );

    } finally {
      requestInProgress.current = false;
      setChecking(false);
    }
  }, [tripId, applyResponse]);


  // Backend health monitoring.
  useEffect(() => {
    let mounted = true;

    const checkHealth = async () => {
      try {
        await api.health();

        if (mounted) {
          setApiOnline(true);
        }

      } catch {
        if (mounted) {
          setApiOnline(false);
        }
      }
    };

    checkHealth();

    const timer = setInterval(
      checkHealth,
      15000
    );

    return () => {
      mounted = false;
      clearInterval(timer);
    };

  }, []);


  // Poll saved analysis from backend.
  // This reads the analysis updated by the backend monitor.
  useEffect(() => {
    if (!tripId) return;

    let mounted = true;

    const pollStatus = async () => {
      if (requestInProgress.current) return;

      try {
        const data = await api.tripStatus(tripId);

        if (!mounted || !data?.analysis) return;

        setResult(previous => {
          if (!previous) return previous;

          return mapAnalysis(
            data.analysis,
            previous
          );
        });

      } catch (e) {
        if (mounted) {
          setError(
            e.message || "Unable to retrieve latest status."
          );
        }
      }
    };

    const timer = setInterval(
      pollStatus,
      60000
    );

    return () => {
      mounted = false;
      clearInterval(timer);
    };

  }, [tripId, mapAnalysis]);


  const scrollToForm = () => {
    document
      .getElementById("trip-form")
      ?.scrollIntoView({
        behavior: "smooth"
      });
  };


  return (
    <>
      <HeroBanner onStart={scrollToForm} />

      <div className="system-strip">

        <span className={
          apiOnline
            ? "system-online"
            : "system-offline"
        }>
          {apiOnline
            ? <Wifi size={14} />
            : <WifiOff size={14} />
          }

          Backend {apiOnline ? "Connected" : "Offline"}
        </span>

        <span>
          {result
            ? "SCENARIO: DEMO DATA"
            : "WAITING FOR JOURNEY"
          }
        </span>

        {tripId && (
          <span>
            Backend status refresh: 1 min
            {" · "}
            Last checked: {lastChecked || "—"}
          </span>
        )}

        {tripId && (
          <button
            className="refresh-check"
            onClick={checkNow}
            disabled={checking || loading}
            type="button"
          >
            <RefreshCw size={14} />
            {checking ? "Checking..." : "Check now"}
          </button>
        )}

      </div>


      <div className="dashboard-grid">

        <TripForm
          onCalculate={createTrip}
          loading={loading}
        />

        <LiveStatus
          result={result}
          checking={checking}
          lastChecked={lastChecked}
          onCheck={checkNow}
        />

        <RiskCard result={result} />

      </div>


      <div className="bottom-grid">

        <ConnectionTimeline
          result={result}
        />

        <AlternateTrains
          trains={alternatives}
        />

      </div>


      {error && (
        <div className="error-message">
          {error}
        </div>
      )}

    </>
  );
}

export default Home;
