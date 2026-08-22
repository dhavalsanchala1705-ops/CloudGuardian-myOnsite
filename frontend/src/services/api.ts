import axios from 'axios';

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000';

const apiClient = axios.create({
  baseURL: API_BASE_URL,
  timeout: 10000,
});

export const getHealth = async () => {
  const response = await apiClient.get('/health');
  return response.data;
};

export const getViolations = async () => {
  const response = await apiClient.get('/violations');
  return response.data;
};

export const getAuditLogs = async () => {
  const response = await apiClient.get('/audit');
  return response.data;
};

export const getResources = async () => {
  const response = await apiClient.get('/resources');
  return response.data;
};

export const triggerScan = async () => {
  const response = await apiClient.post('/scan');
  return response.data;
};

export const triggerRemediation = async () => {
  const response = await apiClient.post('/remediate');
  return response.data;
};

export const triggerRollback = async () => {
  const response = await apiClient.post('/rollback');
  return response.data;
};

export const simulateAttack = async () => {
  const response = await apiClient.post('/simulate-attack');
  return response.data;
};