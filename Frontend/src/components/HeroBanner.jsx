
import { ArrowRight, TrainFront } from "lucide-react";

function HeroBanner({ onStart }) {
  return (
    <section className="hero">
      <div className="hero-sun" />

      <div className="hero-content">
        <span className="hero-tag">
          YOUR WINTER TRAVEL COMPANION
        </span>

        <h2>
          Don't miss your
          <br />
          <span>next connection.</span>
        </h2>

        <p>
          Track your trains, calculate connection risks
          and find alternatives before it's too late.
        </p>

        <button onClick={onStart}>
          Plan Your Journey
          <ArrowRight size={16} />
        </button>
      </div>

      <div className="hero-train">
        <TrainFront size={150} strokeWidth={1} />
      </div>

      <div className="hero-decoration">
        TRAVEL SMART · STAY AHEAD
      </div>
    </section>
  );
}

export default HeroBanner;
