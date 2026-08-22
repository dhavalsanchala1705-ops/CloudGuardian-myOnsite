import React from 'react';
import { useState } from 'react';
import { simulateAttack } from '../services/api';

const AttackSimulator = () => {
    const [loading, setLoading] = useState(false);
    const [message, setMessage] = useState('');

    const handleSimulateAttack = async (attackType) => {
        setLoading(true);
        setMessage('');

        try {
            const response = await simulateAttack(attackType);
            if (response.status === 200) {
                setMessage(`Successfully simulated ${attackType} attack.`);
            } else {
                setMessage(`Failed to simulate ${attackType} attack.`);
            }
        } catch (error) {
            setMessage(`Error: ${error.message}`);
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
            {message && <p>{message}</p>}
        </div>
    );
};

export default AttackSimulator;