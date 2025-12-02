import React, { useState } from "react";
import "./Climate.css";

const Climate = () => {
  const [city, setCity] = useState("");
  const [weather, setWeather] = useState(null);

  const getClimateInfo = () => {
    if (!city.trim()) return;

    const mockWeather = {
      temp: Math.floor(Math.random() * 15) + 20,
      condition: ["Sunny", "Cloudy", "Rainy"][Math.floor(Math.random() * 3)],
      alert: "No warning"
    };

    setWeather(mockWeather);
  };

  return (
    <div className="module-container climate-container">
      <h1>Climate Safety</h1>

      <input
        type="text"
        placeholder="Enter city name"
        value={city}
        onChange={(e) => setCity(e.target.value)}
      />

      <button onClick={getClimateInfo}>Check Weather</button>

      {weather && (
        <div className="result">
          <p><strong>Temperature:</strong> {weather.temp}°C</p>
          <p><strong>Condition:</strong> {weather.condition}</p>
          <p><strong>Alert:</strong> {weather.alert}</p>
        </div>
      )}
    </div>
  );
};

export default Climate;
