import React, { useEffect, useState } from 'react';
import { fetchAuditLogs } from '../services/api';
import { AuditLog } from '../types/audit';

const AuditTable: React.FC = () => {
    const [auditLogs, setAuditLogs] = useState<AuditLog[]>([]);
    const [loading, setLoading] = useState<boolean>(true);

    useEffect(() => {
        const getAuditLogs = async () => {
            try {
                const logs = await fetchAuditLogs();
                setAuditLogs(logs);
            } catch (error) {
                console.error('Error fetching audit logs:', error);
            } finally {
                setLoading(false);
            }
        };

        getAuditLogs();
    }, []);

    if (loading) {
        return <div>Loading...</div>;
    }

    return (
        <div className="overflow-x-auto">
            <table className="min-w-full border-collapse border border-gray-200">
                <thead>
                    <tr>
                        <th className="border border-gray-300 p-2">Timestamp</th>
                        <th className="border border-gray-300 p-2">Action</th>
                        <th className="border border-gray-300 p-2">Resource</th>
                        <th className="border border-gray-300 p-2">Result</th>
                        <th className="border border-gray-300 p-2">Triggered By</th>
                    </tr>
                </thead>
                <tbody>
                    {auditLogs.map((log) => (
                        <tr key={log.id}>
                            <td className="border border-gray-300 p-2">{log.timestamp}</td>
                            <td className="border border-gray-300 p-2">{log.action}</td>
                            <td className="border border-gray-300 p-2">{log.resource}</td>
                            <td className="border border-gray-300 p-2">{log.result}</td>
                            <td className="border border-gray-300 p-2">{log.triggered_by}</td>
                        </tr>
                    ))}
                </tbody>
            </table>
        </div>
    );
};

export default AuditTable;