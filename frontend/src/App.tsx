import React from 'react';
import { BrowserRouter as Router, Route, Routes } from 'react-router-dom';
import Layout from './components/Layout';
import Dashboard from './pages/Dashboard';
import Violations from './pages/Violations';
import AuditLogs from './pages/AuditLogs';
import Heatmap from './pages/Heatmap';
import Resources from './pages/Resources';
import AttackSimulator from './pages/AttackSimulator';
import './index.css';

const App: React.FC = () => {
  return (
    <Router>
      <Layout>
        <Routes>
          <Route path="/" element={<Dashboard />} />
          <Route path="/violations" element={<Violations />} />
          <Route path="/audit-logs" element={<AuditLogs />} />
          <Route path="/heatmap" element={<Heatmap />} />
          <Route path="/resources" element={<Resources />} />
          <Route path="/attack-simulator" element={<AttackSimulator />} />
        </Routes>
      </Layout>
    </Router>
  );
};

export default App;