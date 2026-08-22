import React from 'react';
import { useState } from 'react';
import { simulateAttack } from '../services/api';

const AttackSimulator: React.FC = () => {
    const [loading, setLoading] = useState(false);
    const [error, setError] = useState<string | null>(null);
    const [success, setSuccess] = useState<string | null>(null);

    const handleSimulateAttack = async (attackType: string) => {
        setLoading(true);
        setError(null);
        setSuccess(null);
        try {
            await simulateAttack(attackType);
            setSuccess(`Successfully simulated ${attackType} attack.`);
        } catch (err) {
            setError(`Failed to simulate ${attackType} attack: ${err}`);
        } finally {
            setLoading(false);
        }
    };

    return (
        <div className="attack-simulator">
            <h2>Attack Simulator</h2>
            <div>
                <button onClick={() => handleSimulateAttack('Public Database Vulnerability')} disabled={loading}>
                    Simulate Public Database Vulnerability
                </button>
                <button onClick={() => handleSimulateAttack('Open SSH Vulnerability')} disabled={loading}>
                    Simulate Open SSH Vulnerability
                </button>
                <button onClick={() => handleSimulateAttack('Unencrypted Storage')} disabled={loading}>
                    Simulate Unencrypted Storage
                </button>
            </div>
            {loading && <p>Loading...</p>}
            {error && <p className="error">{error}</p>}
            {success && <p className="success">{success}</p>}
        </div>
    );
};

export default AttackSimulator;