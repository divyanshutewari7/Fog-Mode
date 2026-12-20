
import { TrainFront, ArrowUpRight } from "lucide-react";

function AlternateTrains({ trains = [], onSelectTrain }) {

  const alternatives = Array.isArray(trains) ? trains : [];

  return (
    <section className="panel">

      <div className="section-heading">
        <div>
          <span className="eyebrow">BACKUP OPTIONS</span>
          <h3>Alternative Trains</h3>
        </div>

        <span className="view-all">
          {alternatives.length} OPTIONS
        </span>
      </div>

      {alternatives.length === 0 ? (
        <p className="data-note">
          No matching demo alternatives found for this connection.
        </p>
      ) : (
        <div className="alternative-list">

          {alternatives.map((train, index) => (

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
                <strong>
                  {train.departure || train.scheduledDeparture || "N/A"}
                </strong>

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
        These are illustrative demo options, not confirmed railway
        schedules or live availability. Verify before travelling.
      </p>

    </section>
  );
}

export default AlternateTrains;
