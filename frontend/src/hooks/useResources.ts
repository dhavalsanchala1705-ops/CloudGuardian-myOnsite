import { useEffect, useState } from 'react';
import { fetchResources } from '../services/api';
import { Resource } from '../types/resource';

const useResources = () => {
    const [resources, setResources] = useState<Resource[]>([]);
    const [loading, setLoading] = useState<boolean>(true);
    const [error, setError] = useState<string | null>(null);

    useEffect(() => {
        const getResources = async () => {
            try {
                const data = await fetchResources();
                setResources(data);
            } catch (err) {
                setError('Failed to fetch resources');
            } finally {
                setLoading(false);
            }
        };

        getResources();
    }, []);

    return { resources, loading, error };
};

export default useResources;