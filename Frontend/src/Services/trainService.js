
import trains from "../data/trains.json";

export function getTrainByNumber(number) {
  if (!number) return null;

  const trainNumber = String(number).trim();

  return (
    trains.find(
      train => train.number === trainNumber
    ) || null
  );
}

export function getAlternativeTrains(excludedNumber) {
  if (!excludedNumber) return [];

  const excluded = String(excludedNumber).trim();

  return trains
    .filter(train =>
      train.number !== excluded &&
      (train.departure || train.scheduledDeparture)
    )
    .sort((a, b) => {
      const timeA = a.departure || a.scheduledDeparture;
      const timeB = b.departure || b.scheduledDeparture;

      return timeA.localeCompare(timeB);
    });
}
