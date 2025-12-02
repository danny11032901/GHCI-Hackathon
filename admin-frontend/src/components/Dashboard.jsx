import React from "react";
import { Link } from "react-router-dom";
import "./Dashboard.css";

const Dashboard = () => {
  return (
    <div className="dashboard-container">
      <header className="dashboard-header">
        <h1>Community Connect AI Dashboard</h1>
        <p>Your central hub for AI-powered community support</p>
        <Link to="/" className="back-button">← Back to Home</Link>
      </header>

      <section className="dashboard-cards">
        <div className="dashboard-card">
          <h2>Health Assistant</h2>
          <p>Get instant health guidance and safety tips.</p>
          <button>Open</button>
        </div>

        <div className="dashboard-card">
          <h2>Education Helper</h2>
          <p>Access learning tools and resources.</p>
          <button>Open</button>
        </div>

        <div className="dashboard-card">
          <h2>Climate Monitor</h2>
          <p>Track weather alerts and climate safety info.</p>
          <button>Open</button>
        </div>

        <div className="dashboard-card">
          <h2>AI Chatbot</h2>
          <p>Ask anything and get AI-powered answers.</p>
          <button>Chat Now</button>
        </div>
      </section>
    </div>
  );
};

export default Dashboard;
