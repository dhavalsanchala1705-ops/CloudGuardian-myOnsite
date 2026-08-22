export const formatDate = (dateString: string): string => {
    const options: Intl.DateTimeFormatOptions = { 
        year: 'numeric', 
        month: '2-digit', 
        day: '2-digit', 
        hour: '2-digit', 
        minute: '2-digit', 
        second: '2-digit', 
        hour12: false 
    };
    return new Date(dateString).toLocaleString('en-US', options);
};

export const formatSeverity = (severity: string): string => {
    const severityMap: { [key: string]: string } = {
        critical: 'Critical',
        high: 'High',
        medium: 'Medium',
        low: 'Low',
    };
    return severityMap[severity] || 'Unknown';
};

export const formatRiskScore = (score: number): string => {
    return score.toFixed(2);
};