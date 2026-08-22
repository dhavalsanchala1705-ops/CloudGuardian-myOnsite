import React from 'react';
import { Violation } from '../types/violation';

interface ViolationTableProps {
  violations: Violation[];
}

const ViolationTable: React.FC<ViolationTableProps> = ({ violations }) => {
  return (
    <div className="overflow-x-auto">
      <table className="min-w-full divide-y divide-gray-200">
        <thead className="bg-gray-50">
          <tr>
            <th scope="col" className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
              Rule
            </th>
            <th scope="col" className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
              Resource
            </th>
            <th scope="col" className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
              Severity
            </th>
            <th scope="col" className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
              Status
            </th>
          </tr>
        </thead>
        <tbody className="bg-white divide-y divide-gray-200">
          {violations.map((violation) => (
            <tr key={violation.id}>
              <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">{violation.rule_name}</td>
              <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">{violation.resource_name}</td>
              <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">{violation.severity}</td>
              <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">{violation.status}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
};

export default ViolationTable;