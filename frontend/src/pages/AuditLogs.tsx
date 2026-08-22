import React, { useEffect, useState } from 'react';
import { fetchAuditLogs } from '../services/api';
import AuditTable from '../components/AuditTable';

const AuditLogs = () => {
    const [auditLogs, setAuditLogs] = useState([]);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState(null);

    useEffect(() => {
        const getAuditLogs = async () => {
            try {
                const logs = await fetchAuditLogs();
                setAuditLogs(logs);
            } catch (err) {
                setError(err.message);
            } finally {
                setLoading(false);
            }
        };

        getAuditLogs();
    }, []);

    if (loading) {
        return <div>Loading...</div>;
    }

    if (error) {
        return <div>Error: {error}</div>;
    }

    return (
        <div>
            <h1>Audit Logs</h1>
            <AuditTable logs={auditLogs} />
        </div>
    );
};

export default AuditLogs;