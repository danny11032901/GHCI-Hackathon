import React, { useState } from "react";
import "./Education.css";

const quiz = [
  { q: "What is 10 + 5?", a: "15" },
  { q: "Capital of India?", a: "new delhi" },
  { q: "What planet do we live on?", a: "earth" }
];

const Education = () => {
  const [index, setIndex] = useState(0);
  const [answer, setAnswer] = useState("");
  const [feedback, setFeedback] = useState("");

  const checkAnswer = () => {
    if (answer.toLowerCase() === quiz[index].a) {
      setFeedback("✅ Correct!");
    } else {
      setFeedback("❌ Incorrect, try again.");
    }
  };

  const nextQuestion = () => {
    setIndex((prev) => (prev + 1) % quiz.length);
    setAnswer("");
    setFeedback("");
  };

  return (
    <div className="module-container education-container">
      <h1>Education Support</h1>

      <h3>{quiz[index].q}</h3>

      <input
        type="text"
        value={answer}
        onChange={(e) => setAnswer(e.target.value)}
        placeholder="Your answer"
      />

      <div>
        <button onClick={checkAnswer}>Submit</button>
        <button onClick={nextQuestion}>Next</button>
      </div>

      {feedback && <p className="result">{feedback}</p>}
    </div>
  );
};

export default Education;
