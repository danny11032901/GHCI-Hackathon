import React from "react";
import { Link } from "react-router-dom";
import "./LandingPage.css";

const LandingPage = () => {
  return (
    <div className="landing-container">

      {/* Header / Hero Section */}
      <header className="hero-section">
        <h1 className="hero-title">Community Connect AI</h1>
        <p className="hero-subtitle">
          AI-powered assistant delivering health, education, and climate safety guidance to underserved communities.
        </p>
        <Link to="/dashboard" className="hero-button">Get Started</Link>
      </header>

      {/* ✅ FIXED & WORKING FEATURES SECTION */}
      <section className="features-section">
        <h2 className="features-title">Our Features</h2>

        <div className="features-grid">
          <FeatureCard 
            icon="💊"
            title="Health Guidance"
            description="Receive easy-to-understand health advice tailored to your community."
            link="/dashboard/health"
          />

          <FeatureCard 
            icon="📚"
            title="Education Support"
            description="Access educational resources and guidance for students and teachers."
            link="/dashboard/education"
          />

          <FeatureCard 
            icon="🌦️"
            title="Climate Safety"
            description="Stay informed about weather conditions and natural hazards."
            link="/dashboard/climate"
          />

          <FeatureCard 
            icon="🤖"
            title="AI Assistant"
            description="Ask questions and get instant answers powered by AI."
            link="/dashboard/ai"
          />
        </div>
      </section>

      {/* Footer */}
      <footer className="footer">
        © 2025 Community Connect AI. All rights reserved.
      </footer>
    </div>
  );
};

/* ✅ Feature Cards are now clickable and functional */
const FeatureCard = ({ icon, title, description, link }) => (
  <Link to={link} className="feature-card">
    <div className="feature-icon">{icon}</div>
    <h3 className="feature-title">{title}</h3>
    <p className="feature-desc">{description}</p>
  </Link>
);

export default LandingPage;
