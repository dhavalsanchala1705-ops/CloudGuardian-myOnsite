import { useEffect, useState } from 'react';
import { fetchViolations } from '../services/api';
import { Violation } from '../types/violation';

const useViolations = () => {
    const [violations, setViolations] = useState<Violation[]>([]);
    const [loading, setLoading] = useState<boolean>(true);
    const [error, setError] = useState<string | null>(null);

    useEffect(() => {
        const loadViolations = async () => {
            try {
                const data = await fetchViolations();
                setViolations(data);
            } catch (err) {
                setError('Failed to fetch violations');
            } finally {
                setLoading(false);
            }
        };

        loadViolations();
    }, []);

    return { violations, loading, error };
};

export default useViolations;