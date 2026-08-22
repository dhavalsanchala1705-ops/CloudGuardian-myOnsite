import React from 'react';
import { useViolations } from '../hooks/useViolations';
import ViolationTable from '../components/ViolationTable';

const Violations = () => {
    const { violations, loading, error } = useViolations();

    if (loading) {
        return <div>Loading...</div>;
    }

    if (error) {
        return <div>Error loading violations: {error.message}</div>;
    }

    return (
        <div>
            <h1>Violations</h1>
            <ViolationTable violations={violations} />
        </div>
    );
};

export default Violations;