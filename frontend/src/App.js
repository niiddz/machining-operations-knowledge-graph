import React, { useState } from "react";
import "./App.css";

function App() {

  const [operation, setOperation] = useState("");
  const [data, setData] = useState([]);
  const [loading, setLoading] = useState(false);

  // =====================================================
  // RUN BACKEND
  // =====================================================

  const runProcess = async () => {

  const trimmedOperation = operation.trim();

  if (!trimmedOperation) {

    alert("Please enter a machining operation");
    return;

  }

  // =====================================
  // ALLOW ONLY ONE OPERATION
  // =====================================

  if (
  trimmedOperation.includes(",") ||
  trimmedOperation.includes(" and ") ||
  trimmedOperation.includes("&") ||
  trimmedOperation.includes("+") ||
  trimmedOperation.includes("/") ||
  trimmedOperation.includes("|")
) {

  alert("Please enter only one machining operation at a time.");
  return;
  }

  setLoading(true);
  setData([]);

  try {

    const response = await fetch("http://localhost:5000/run", {

      method: "POST",

      headers: {
        "Content-Type": "application/json"
      },

      body: JSON.stringify({
        operation: trimmedOperation
      })

    });

    const result = await response.json();

    console.log(result);

    if (result.success) {

      setData(result.data || []);

    } else {

      alert("Backend Error");

    }

  } catch (error) {

    console.log(error);

    alert("Server connection failed");

  }

  setLoading(false);

};

  // =====================================================
  // ENTER KEY SEARCH
  // =====================================================

  const handleKeyPress = (e) => {

    if (e.key === "Enter") {
      runProcess();
    }

  };
return (

  <div className="app">

    {/* HEADER */}

    <div className="header">

      <h1>
        Machining Operations Knowledge Graph
      </h1>

      <p>
        AI-powered intelligent machining operation analysis system
      </p>

    </div>

    {/* SEARCH */}

    <div className="search-container">

      <div className="search-box">

        <input
          type="text"
          placeholder="Search machining operation (e.g. drilling, turning, milling)"
          value={operation}
          onChange={(e) => setOperation(e.target.value)}
        />

        <button onClick={() => runProcess()}>
          Search
        </button>

      </div>

    </div>

    {/* RESULTS */}

    <div className="result-section">

      <div className="result-header">

        <h2>
          Technical Operation Details
        </h2>

        <p>
          Structured AI-generated machining knowledge
        </p>

      </div>

      <div className="table-wrapper">

        {loading ? (

          <div className="loading">
            Processing...
          </div>

        ) : data.length > 0 ? (

          <table>

            <thead>

              <tr>

                <th className="category-column">
                  Category
                </th>

                <th className="name-column">
                  Name
                </th>

                <th className="description-column">
                  Description
                </th>

                <th className="value-column">
                  Technical Value
                </th>

              </tr>

            </thead>

            <tbody>

  {data.map((item, index) => {

    const showCategory =
      index === 0 ||
      data[index - 1].type !== item.type;

    return (

      <tr key={index}>

        <td className="category-column">
          {showCategory ? item.type : ""}
        </td>

        <td className="name-column">
          {item.name}
        </td>

        <td className="description-column">
          {item.description}
        </td>

        <td className="value-column">
          {item.value}
        </td>

      </tr>

    );

  })}

</tbody>

          </table>

        ) : (

          <div className="empty-message">

            <h3>
              Search any machining operation
            </h3>

            <p>
              to generate technical insights.
            </p>

          </div>

        )}

      </div>

    </div>

  </div>

);

}

export default App;