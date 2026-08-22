import React from 'react';

const Header: React.FC = () => {
    return (
        <header className="bg-gray-800 text-white p-4">
            <h1 className="text-2xl font-bold">CloudGuardian Sentinel</h1>
            <nav className="mt-2">
                <ul className="flex space-x-4">
                    <li><a href="/" className="hover:underline">Dashboard</a></li>
                    <li><a href="/violations" className="hover:underline">Violations</a></li>
                    <li><a href="/audit" className="hover:underline">Audit Logs</a></li>
                    <li><a href="/heatmap" className="hover:underline">Heatmap</a></li>
                    <li><a href="/resources" className="hover:underline">Resources</a></li>
                    <li><a href="/attack-simulator" className="hover:underline">Attack Simulator</a></li>
                </ul>
            </nav>
        </header>
    );
};

export default Header;