import React from 'react';

interface MetricCardProps {
  title: string;
  value: number;
  description: string;
  icon: React.ReactNode;
}

const MetricCard: React.FC<MetricCardProps> = ({ title, value, description, icon }) => {
  return (
    <div className="bg-white shadow-md rounded-lg p-4 flex items-center">
      <div className="mr-4 text-blue-500">
        {icon}
      </div>
      <div>
        <h2 className="text-lg font-semibold">{title}</h2>
        <p className="text-2xl font-bold">{value}</p>
        <p className="text-gray-600">{description}</p>
      </div>
    </div>
  );
};

export default MetricCard;