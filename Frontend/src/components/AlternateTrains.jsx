
import { TrainFront, ArrowUpRight } from "lucide-react";

function AlternateTrains({
  trains = [],
  onSelectTrain
}) {
  const getDeparture = (train) => {
    return (
      train.departure ||
      train.scheduledDeparture ||
      "N/A"
    );
  };

  return (
    <section className="panel">

      <div className="section-heading">
        <div>
          <span className="eyebrow">BACKUP OPTIONS</span>
          <h3>Alternative Trains</h3>
        </div>

        <span className="view-all">
          {trains.length} OPTIONS
        </span>
      </div>

      {trains.length === 0 ? (
        <p className="data-note">
          Alternative trains will appear here after
          checking your journey.
        </p>
      ) : (
        <div className="alternative-list">

          {trains.map((train, index) => (
            <div
              className="alternative-row"
              key={train.number || train.trainNumber || index}
            >

              <div className="alt-train-icon">
                <TrainFront size={19} />
              </div>

              <div className="alt-train-info">
                <strong>
                  {train.name || "Unknown Train"}
                </strong>

                <span>
                  Train {train.number || train.trainNumber || "N/A"}
                </span>
              </div>

              <div className="alt-time">
                <strong>{getDeparture(train)}</strong>

                <span>Departure</span>
              </div>

              {onSelectTrain && (
                <button
                  type="button"
                  onClick={() => onSelectTrain(train)}
                  aria-label={`Select ${train.name || "alternate train"}`}
                >
                  <ArrowUpRight size={17} />
                </button>
              )}
            </div>
          ))}

        </div>
      )}

      <p className="data-note">
        Train schedules and availability should be
        verified using reliable railway data.
      </p>

    </section>
  );
}

export default AlternateTrains;
