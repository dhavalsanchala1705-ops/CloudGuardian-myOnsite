export const calculateRiskScore = (violations) => {
    const riskScores = {
        critical: 10,
        high: 5,
        medium: 2,
    };

    let totalScore = 0;

    violations.forEach(violation => {
        totalScore += riskScores[violation.severity] || 0;
    });

    return totalScore;
};

export const calculateRiskReduction = (previousScore, currentScore) => {
    if (previousScore === 0) {
        return currentScore === 0 ? 0 : 100; // If no previous risk, any reduction is 100%
    }
    return Math.max(0, ((previousScore - currentScore) / previousScore) * 100);
};