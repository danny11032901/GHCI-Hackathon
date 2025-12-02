import React from "react";
import { BrowserRouter as Router, Routes, Route, Navigate } from "react-router-dom";
import LandingPage from "./components/LandingPage";
import Dashboard from "./components/Dashboard";

// ✅ Feature pages
import Health from "./components/Health";
import Education from "./components/Education";
import Climate from "./components/Climate";
import AIAssistant from "./components/AIAssistant";

function App() {
  return (
    <Router>
      <Routes>
        {/* Home / Landing Page */}
        <Route path="/" element={<LandingPage />} />

        {/* Main Dashboard */}
        <Route path="/dashboard" element={<Dashboard />} />

        {/* ✅ Feature Routes */}
        <Route path="/dashboard/health" element={<Health />} />
        <Route path="/dashboard/education" element={<Education />} />
        <Route path="/dashboard/climate" element={<Climate />} />
        <Route path="/dashboard/ai" element={<AIAssistant />} />

        {/* Fallback Route */}
        <Route path="*" element={<Navigate to="/" replace />} />
      </Routes>
    </Router>
  );
}

export default App;
