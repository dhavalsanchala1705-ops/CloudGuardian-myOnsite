import React from 'react';
import { Link } from 'react-router-dom';

const Sidebar: React.FC = () => {
    return (
        <div className="sidebar">
            <h2>CloudGuardian Sentinel</h2>
            <ul>
                <li>
                    <Link to="/">Dashboard</Link>
                </li>
                <li>
                    <Link to="/violations">Violations</Link>
                </li>
                <li>
                    <Link to="/audit">Audit Logs</Link>
                </li>
                <li>
                    <Link to="/heatmap">Risk Heatmap</Link>
                </li>
                <li>
                    <Link to="/resources">Resource Inventory</Link>
                </li>
                <li>
                    <Link to="/attack-simulator">Attack Simulator</Link>
                </li>
            </ul>
        </div>
    );
};

export default Sidebar;