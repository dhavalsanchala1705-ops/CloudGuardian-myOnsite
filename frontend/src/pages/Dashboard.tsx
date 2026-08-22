import React, { useEffect, useState } from 'react';
import MetricCard from '../components/MetricCard';
import ViolationTable from '../components/ViolationTable';
import { fetchMetrics, fetchViolations } from '../services/api';

const Dashboard: React.FC = () => {
    const [metrics, setMetrics] = useState(null);
    const [violations, setViolations] = useState([]);

    useEffect(() => {
        const loadData = async () => {
            const metricsData = await fetchMetrics();
            const violationsData = await fetchViolations();
            setMetrics(metricsData);
            setViolations(violationsData);
        };

        loadData();
    }, []);

    return (
        <div className="dashboard">
            <h1 className="text-2xl font-bold">Dashboard</h1>
            <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
                {metrics && (
                    <>
                        <MetricCard title="Current Risk Score" value={metrics.currentRiskScore} />
                        <MetricCard title="Total Violations" value={metrics.totalViolations} />
                        <MetricCard title="Last Scan Time" value={metrics.lastScanTime} />
                    </>
                )}
            </div>
            <h2 className="text-xl font-semibold mt-6">Recent Violations</h2>
            <ViolationTable violations={violations} />
        </div>
    );
};

export default Dashboard;