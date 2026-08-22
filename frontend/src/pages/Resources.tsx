import React, { useEffect, useState } from 'react';
import { getResources } from '../services/api';

const Resources = () => {
    const [resources, setResources] = useState({ aws: {}, gcp: {} });
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState('');

    useEffect(() => {
        const fetchResources = async () => {
            try {
                const data = await getResources();
                setResources(data);
            } catch (err) {
                setError('Failed to fetch resources');
            } finally {
                setLoading(false);
            }
        };

        fetchResources();
    }, []);

    if (loading) {
        return <div>Loading...</div>;
    }

    if (error) {
        return <div>{error}</div>;
    }

    return (
        <div>
            <h1>Resource Inventory</h1>
            <h2>AWS Resources</h2>
            <ul>
                <li>Security Groups: {resources.aws.security_groups}</li>
                <li>RDS: {resources.aws.rds}</li>
                <li>S3: {resources.aws.s3}</li>
            </ul>
            <h2>GCP Resources</h2>
            <ul>
                <li>Firewall Rules: {resources.gcp.firewalls}</li>
                <li>Cloud SQL: {resources.gcp.cloudsql}</li>
            </ul>
        </div>
    );
};

export default Resources;