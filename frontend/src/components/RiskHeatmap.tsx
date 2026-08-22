import React from 'react';
import { useMetrics } from '../hooks/useMetrics';

const RiskHeatmap: React.FC = () => {
    const { currentRiskScore, previousRiskScore, riskReductionPercentage } = useMetrics();

    return (
        <div className="risk-heatmap">
            <h2>Risk Heatmap</h2>
            <div className="heatmap-container">
                {/* Placeholder for heatmap visualization */}
                <div className="heatmap">
                    {/* Visualization logic will go here */}
                </div>
            </div>
            <div className="risk-summary">
                <p>Current Risk Score: {currentRiskScore}</p>
                <p>Previous Risk Score: {previousRiskScore}</p>
                <p>Risk Reduction: {riskReductionPercentage}%</p>
            </div>
        </div>
    );
};

export default RiskHeatmap;