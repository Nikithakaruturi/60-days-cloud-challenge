
import { useEffect, useState } from "react";
import "./App.css";

const API_URL = "http://localhost:5001/api";

function App() {
  const [drills, setDrills] = useState([]);
  const [drillName, setDrillName] = useState("");
  const [failureType, setFailureType] = useState("application_failure");
  const [message, setMessage] = useState("");
  const [loading, setLoading] = useState(false);
  const [backedUp, setBackedUp] = useState({});

  const fetchDrills = async () => {
    try {
      const response = await fetch(`${API_URL}/drills`);
      if (!response.ok) throw new Error("Could not load drills");
      const data = await response.json();
      setDrills(data);
    } catch (error) {
      setMessage(error.message);
    }
  };

  useEffect(() => {
    fetchDrills();
  }, []);

  const createDrill = async (event) => {
    event.preventDefault();
    setLoading(true);
    setMessage("");

    try {
      const response = await fetch(`${API_URL}/drills`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          drill_name: drillName,
          failure_type: failureType,
        }),
      });

      const data = await response.json();
      if (!response.ok) throw new Error(data.error || "Creation failed");

      setDrillName("");
      setMessage(data.message);
      await fetchDrills();
    } catch (error) {
      setMessage(error.message);
    } finally {
      setLoading(false);
    }
  };

  const performAction = async (drillId, action) => {
    setLoading(true);
    setMessage("");

    try {
      const response = await fetch(
        `${API_URL}/drills/${drillId}/${action}`,
        { method: "POST" }
      );

      const data = await response.json();
      if (!response.ok) throw new Error(data.error || "Action failed");

      if (action === "backup") {
        setBackedUp((previous) => ({ ...previous, [drillId]: true }));
      }

      setMessage(data.message || "Operation completed");
      await fetchDrills();
    } catch (error) {
      setMessage(error.message);
    } finally {
      setLoading(false);
    }
  };

  const statusClass = (status) =>
    status.toLowerCase().replaceAll(" ", "-");

  return (
    <main className="dashboard">
      <header className="header">
        <div>
          <h1>Disaster Recovery Drill Simulator</h1>
          <p>Monitor backups, simulate failures, and track recovery.</p>
        </div>
        <button onClick={fetchDrills} className="refresh-button">
          Refresh
        </button>
      </header>

      {message && <div className="message">{message}</div>}

      <section className="summary">
        <div className="summary-card">
          <h3>Total Drills</h3>
          <p>{drills.length}</p>
        </div>
        <div className="summary-card">
          <h3>Recovered</h3>
          <p>{drills.filter((d) => d.status === "Recovered").length}</p>
        </div>
        <div className="summary-card">
          <h3>Failures</h3>
          <p>{drills.filter((d) => d.status === "Failure Simulated").length}</p>
        </div>
      </section>

      <section className="panel">
        <h2>Create Recovery Drill</h2>
        <form onSubmit={createDrill} className="drill-form">
          <input
            type="text"
            placeholder="Enter drill name"
            value={drillName}
            onChange={(event) => setDrillName(event.target.value)}
            required
          />

          <select
            value={failureType}
            onChange={(event) => setFailureType(event.target.value)}
          >
            <option value="application_failure">Application Failure</option>
            <option value="database_failure">Database Failure</option>
            <option value="infrastructure_failure">Infrastructure Failure</option>
          </select>

          <button type="submit" disabled={loading}>
            Create Drill
          </button>
        </form>
      </section>

      <section className="panel">
        <h2>Recovery Drill History</h2>

        {drills.length === 0 ? (
          <p>No drills available. Create your first drill above.</p>
        ) : (
          <div className="table-container">
            <table>
              <thead>
                <tr>
                  <th>ID</th>
                  <th>Drill Name</th>
                  <th>Failure Type</th>
                  <th>Status</th>
                  <th>RTO</th>
                  <th>RPO</th>
                  <th>Actions</th>
                </tr>
              </thead>
              <tbody>
                {drills.map((drill) => (
                  <tr key={drill.id}>
                    <td>{drill.id}</td>
                    <td>{drill.drill_name}</td>
                    <td>{drill.failure_type}</td>
                    <td>
                      <span className={`status ${statusClass(drill.status)}`}>
                        {drill.status}
                      </span>
                    </td>
                    <td>{drill.rto_seconds ?? "-"} sec</td>
                    <td>{drill.rpo_seconds ?? "-"} sec</td>
                    <td>
                      <div className="actions">
                        {drill.status === "Created" && (
                          <>
                            <button
                              disabled={loading || backedUp[drill.id]}
                              onClick={() => performAction(drill.id, "backup")}
                            >
                              {backedUp[drill.id] ? "Backed Up" : "Backup"}
                            </button>
                            <button
                              disabled={loading || !backedUp[drill.id]}
                              onClick={() =>
                                performAction(drill.id, "simulate-failure")
                              }
                            >
                              Simulate Failure
                            </button>
                          </>
                        )}

                        {drill.status === "Failure Simulated" && (
                          <button
                            disabled={loading}
                            onClick={() => performAction(drill.id, "restore")}
                          >
                            Restore
                          </button>
                        )}

                        {drill.status === "Recovered" && (
                          <span>Recovery complete</span>
                        )}
                      </div>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </section>
    </main>
  );
}

export default App;
