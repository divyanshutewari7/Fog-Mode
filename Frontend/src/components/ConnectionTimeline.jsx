
import {
  TrainFront,
  MapPin,
  Flag,
  Clock
} from "lucide-react";

function ConnectionTimeline({ result }) {
  if (!result) {
    return (
      <section className="panel">
        <div className="section-heading">
          <div>
            <span className="eyebrow">YOUR ROUTE</span>
            <h3>Connection Timeline</h3>
          </div>
        </div>

        <p className="data-note">
          Enter your train details to see your journey timeline.
        </p>
      </section>
    );
  }

  return (
    <section className="panel">
      <div className="section-heading">
        <div>
          <span className="eyebrow">YOUR ROUTE</span>
          <h3>Connection Timeline</h3>
        </div>

        <span className="journey-tag">2 TRAINS</span>
      </div>

      <div className="timeline">
        <div className="timeline-item">
          <div className="timeline-marker">
            <TrainFront size={17} />
          </div>

          <div>
            <span>FIRST TRAIN ARRIVAL</span>
            <h4>{result.arrivalTime}</h4>
            <p>Train {result.train1.number}</p>
          </div>
        </div>

        <div className="timeline-item">
          <div className="timeline-marker transfer">
            <MapPin size={17} />
          </div>

          <div>
            <span>CHANGE STATION</span>
            <h4>{result.station}</h4>
            <p>{result.transferTime} minutes for platform transfer</p>
          </div>
        </div>

        <div className="timeline-item">
          <div className="timeline-marker destination">
            <Flag size={17} />
          </div>

          <div>
            <span>SECOND TRAIN DEPARTURE</span>
            <h4>{result.departureTime}</h4>
            <p>Train {result.train2.number}</p>
          </div>
        </div>
      </div>

      <div className="buffer-info">
        <Clock size={16} />
        Available connection time:
        <strong>{result.spareTime} minutes</strong>
      </div>
    </section>
  );
}

export default ConnectionTimeline;
