import { useEffect, useState } from 'react';
import { fetchAuditLogs } from '../services/api';
import { AuditLog } from '../types/audit';

const useAuditLogs = () => {
    const [auditLogs, setAuditLogs] = useState<AuditLog[]>([]);
    const [loading, setLoading] = useState<boolean>(true);
    const [error, setError] = useState<string | null>(null);

    useEffect(() => {
        const getAuditLogs = async () => {
            try {
                const logs = await fetchAuditLogs();
                setAuditLogs(logs);
            } catch (err) {
                setError('Failed to fetch audit logs');
            } finally {
                setLoading(false);
            }
        };

        getAuditLogs();
    }, []);

    return { auditLogs, loading, error };
};

export default useAuditLogs;