import React, { useState } from "react";
import "./Health.css";

const Health = () => {
  const [symptom, setSymptom] = useState("");
  const [advice, setAdvice] = useState("");

  const getHealthAdvice = () => {
    if (!symptom.trim()) {
      setAdvice("Please enter your symptom.");
      return;
    }

    const s = symptom.toLowerCase();

    if (s.includes("fever")) {
      setAdvice("You may have an infection. Stay hydrated and take rest. Consult a doctor if fever lasts more than 2 days.");
    } else if (s.includes("cough")) {
      setAdvice("Warm fluids and steam inhalation can help. Seek medical care if severe.");
    } else if (s.includes("headache")) {
      setAdvice("Try resting in a dark room and drink water. Persistent headaches need medical attention.");
    } else {
      setAdvice("General advice: Rest well and maintain hydration. Consult a professional if symptoms worsen.");
    }
  };

  return (
    <div className="module-container health-container">
      <h1>Health Guidance</h1>
      <p>Describe your symptom:</p>

      <input
        type="text"
        placeholder="e.g. fever, cough"
        value={symptom}
        onChange={(e) => setSymptom(e.target.value)}
      />

      <button onClick={getHealthAdvice}>Get Advice</button>

      {advice && <p className="result">{advice}</p>}
    </div>
  );
};

export default Health;
