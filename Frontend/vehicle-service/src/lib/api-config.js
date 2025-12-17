// API Configuration
// This file contains the base URL for our backend API

export const API_BASE_URL = 'http://127.0.0.1:8000';

// Helper function to handle API responses
export const handleResponse = async (response) => {
  if (!response.ok) {
    const error = await response.json().catch(() => ({ detail: 'An error occurred' }));
    throw new Error(error.detail || 'Something went wrong');
  }
  return response.json();
};

// Helper function to handle API errors
export const handleError = (error) => {
  console.error('API Error:', error);
  return error.message || 'An unexpected error occurred';
};
