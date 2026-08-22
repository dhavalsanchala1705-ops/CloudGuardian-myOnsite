import React, { useEffect, useState } from 'react';
import { fetchResourceInventory } from '../services/api';

const ResourceInventory: React.FC = () => {
    const [resources, setResources] = useState<{ aws: any; gcp: any }>({ aws: {}, gcp: {} });
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState<string | null>(null);

    useEffect(() => {
        const getResources = async () => {
            try {
                const data = await fetchResourceInventory();
                setResources(data);
            } catch (err) {
                setError('Failed to fetch resource inventory');
            } finally {
                setLoading(false);
            }
        };

        getResources();
    }, []);

    if (loading) {
        return <div>Loading...</div>;
    }

    if (error) {
        return <div>{error}</div>;
    }

    return (
        <div>
            <h2>Resource Inventory</h2>
            <h3>AWS Resources</h3>
            <ul>
                {Object.entries(resources.aws).map(([key, value]) => (
                    <li key={key}>{`${key}: ${value}`}</li>
                ))}
            </ul>
            <h3>GCP Resources</h3>
            <ul>
                {Object.entries(resources.gcp).map(([key, value]) => (
                    <li key={key}>{`${key}: ${value}`}</li>
                ))}
            </ul>
        </div>
    );
};

export default ResourceInventory;