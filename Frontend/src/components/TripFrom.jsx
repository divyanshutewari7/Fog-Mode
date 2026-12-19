
import { useState } from "react";

import {
  TrainFront,
  ArrowRightLeft,
  MapPin,
  Clock,
  Mail,
  RefreshCw
} from "lucide-react";

function TripForm({ onCalculate, loading }) {
  const [train1, setTrain1] = useState("12301");
  const [train2, setTrain2] = useState("14217");
  const [station, setStation] = useState("Moradabad");
  const [email, setEmail] = useState("");
  const [transferTime, setTransferTime] = useState("10");
  const [scenario, setScenario] = useState("safe");
  const [interval, setInterval] = useState("5");
  const [error, setError] = useState("");

  const submit = (e) => {
    e.preventDefault();
    setError("");

    const firstTrain = train1.trim();
    const secondTrain = train2.trim();
    const changeStation = station.trim();

    if (!firstTrain || !secondTrain || !changeStation) {
      setError("Please fill all required journey details.");
      return;
    }

    if (firstTrain === secondTrain) {
      setError("Please select two different trains.");
      return;
    }

    if (email && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) {
      setError("Please enter a valid email address.");
      return;
    }

    if (Number(transferTime) <= 0 || Number(interval) <= 0) {
      setError("Transfer time and check interval must be positive.");
      return;
    }

    onCalculate({
      train1: firstTrain,
      train2: secondTrain,
      station: changeStation,
      email: email.trim(),
      transferTime: Number(transferTime),
      scenario,
      check_interval_minutes: Number(interval)
    });
  };

  return (
    <section className="panel" id="trip-form">

      <div className="panel-heading">
        <div className="heading-icon">
          <TrainFront size={21} />
        </div>

        <div>
          <h3>Plan Your Journey</h3>
          <p>Choose your trains and monitor your connection</p>
        </div>
      </div>

      <form onSubmit={submit}>

        <div className="train-inputs">

          <div className="train-field">
            <span>TRAIN 1</span>

            <input
              value={train1}
              onChange={(e) => setTrain1(e.target.value)}
              placeholder="Train number"
              required
            />

            <small>First train</small>
          </div>

          <div className="swap-icon">
            <ArrowRightLeft size={17} />
          </div>

          <div className="train-field">
            <span>TRAIN 2</span>

            <input
              value={train2}
              onChange={(e) => setTrain2(e.target.value)}
              placeholder="Train number"
              required
            />

            <small>Connecting train</small>
          </div>

        </div>

        <label className="form-field">
          <span>
            <MapPin size={13} /> CHANGE STATION
          </span>

          <input
            value={station}
            onChange={(e) => setStation(e.target.value)}
            placeholder="Enter connecting station"
            required
          />
        </label>

        <label className="form-field">
          <span>
            <Mail size={13} /> EMAIL (OPTIONAL)
          </span>

          <input
            type="email"
            value={email}
            onChange={(e) => setEmail(e.target.value)}
            placeholder="you@example.com"
          />
        </label>

        <label className="form-field">
          <span>
            <Clock size={13} /> PLATFORM TRANSFER TIME
          </span>

          <select
            value={transferTime}
            onChange={(e) => setTransferTime(e.target.value)}
          >
            <option value="5">5 minutes</option>
            <option value="10">10 minutes</option>
            <option value="15">15 minutes</option>
            <option value="20">20 minutes</option>
            <option value="30">30 minutes</option>
          </select>
        </label>

        <label className="form-field">
          <span>DEMO SCENARIO</span>

          <select
            value={scenario}
            onChange={(e) => setScenario(e.target.value)}
          >
            <option value="safe">Safe</option>
            <option value="at_risk">At Risk</option>
            <option value="missed">Likely to Miss</option>
            <option value="uncertain">Uncertain</option>
          </select>
        </label>

        <label className="form-field">
          <span>
            <RefreshCw size={13} /> AUTOMATIC CHECK INTERVAL
          </span>

          <select
            value={interval}
            onChange={(e) => setInterval(e.target.value)}
          >
            <option value="1">Every 1 minute</option>
            <option value="2">Every 2 minutes</option>
            <option value="5">Every 5 minutes</option>
            <option value="10">Every 10 minutes</option>
            <option value="15">Every 15 minutes</option>
            <option value="30">Every 30 minutes</option>
            <option value="60">Every 60 minutes</option>
          </select>
        </label>

        {error && (
          <p className="error-message">{error}</p>
        )}

        <button
          type="submit"
          className="primary-button"
          disabled={loading}
        >
          {loading
            ? "Connecting to backend..."
            : "Save journey & start monitoring →"}
        </button>

        <p className="demo-note">
          Demo railway data · Backend scheduler checks automatically
          at your selected interval.
        </p>

      </form>
    </section>
  );
}

export default TripForm;

