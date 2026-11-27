import { useEffect, useState } from "react";
import { getAdmissionEvents } from "../services/api";

function AdmissionEvents() {
  const [events, setEvents] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    async function loadEvents() {
      try {
        setLoading(true);
        setError("");

        const data = await getAdmissionEvents();

        setEvents(data);
      } catch (err) {
        console.error("Admission events error:", err);

        setError("Unable to load admission events.");
      } finally {
        setLoading(false);
      }
    }

    loadEvents();
  }, []);

  const formatDate = (date) => {
    if (!date) {
      return "Date not available";
    }

    return new Date(date).toLocaleDateString("en-IN", {
      day: "2-digit",
      month: "short",
      year: "numeric",
    });
  };

  const getEventClass = (eventType) => {
    if (eventType === "Application Start") {
      return "event-start";
    }

    if (eventType === "Application Deadline") {
      return "event-deadline";
    }

    if (eventType === "Counselling") {
      return "event-counselling";
    }

    return "event-default";
  };

  if (loading) {
    return (
      <section className="events-section">
        <div className="section-heading">
          <h2>Upcoming Admission Events</h2>
          <p>Loading admission deadlines and important dates...</p>
        </div>
      </section>
    );
  }

  if (error) {
    return (
      <section className="events-section">
        <div className="section-heading">
          <h2>Upcoming Admission Events</h2>
        </div>

        <div className="error-box">
          {error}
        </div>
      </section>
    );
  }

  if (events.length === 0) {
    return (
      <section className="events-section">
        <div className="section-heading">
          <h2>Upcoming Admission Events</h2>
          <p>No admission events are currently available.</p>
        </div>
      </section>
    );
  }

  return (
    <section className="events-section">
      <div className="section-heading">
        <h2>Upcoming Admission Events</h2>
        <p>
          Important application deadlines, opening dates and
          counselling schedules.
        </p>
      </div>

      <div className="events-grid">
        {events.map((event) => (
          <article
            className={`event-card ${getEventClass(
              event.event_type
            )}`}
            key={event.id}
          >
            <div className="event-header">
              <span className="event-type">
                {event.event_type}
              </span>

              <span className="academic-year">
                {event.academic_year}
              </span>
            </div>

            <h3>{event.description}</h3>

            <div className="event-dates">
              <div>
                <span>Start</span>
                <strong>
                  {formatDate(event.start_date)}
                </strong>
              </div>

              <div>
                <span>End</span>
                <strong>
                  {formatDate(event.end_date)}
                </strong>
              </div>
            </div>

            <div className="event-info">
              <p>
                <strong>College ID:</strong>{" "}
                {event.college_id}
              </p>

              <p>
                <strong>Program ID:</strong>{" "}
                {event.program_id}
              </p>
            </div>

            {event.source_document && (
              <small className="event-source">
                Source: {event.source_document}
              </small>
            )}
          </article>
        ))}
      </div>
    </section>
  );
}

export default AdmissionEvents;