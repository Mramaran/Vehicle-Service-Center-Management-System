// App Context - Global state management using Context API
'use client';

import React, { createContext, useContext, useState, useCallback, useEffect } from 'react';

const AppContext = createContext();

export function AppProvider({ children }) {
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [success, setSuccess] = useState(null);

  // Global error handler for unhandled promise rejections
  useEffect(() => {
    const handleUnhandledRejection = (event) => {
      console.error('Unhandled promise rejection:', event.reason);
      showError(event.reason?.message || 'An unexpected error occurred');
    };

    const handleError = (event) => {
      console.error('Global error:', event.error);
      showError(event.error?.message || 'An unexpected error occurred');
    };

    window.addEventListener('unhandledrejection', handleUnhandledRejection);
    window.addEventListener('error', handleError);

    return () => {
      window.removeEventListener('unhandledrejection', handleUnhandledRejection);
      window.removeEventListener('error', handleError);
    };
  }, []);

  // Show loading state
  const showLoading = useCallback(() => setLoading(true), []);
  const hideLoading = useCallback(() => setLoading(false), []);

  // Show error message
  const showError = useCallback((message) => {
    setError(message);
    setTimeout(() => setError(null), 5000); // Auto-hide after 5 seconds
  }, []);

  // Show success message
  const showSuccess = useCallback((message) => {
    setSuccess(message);
    setTimeout(() => setSuccess(null), 3000); // Auto-hide after 3 seconds
  }, []);

  // Clear all messages
  const clearMessages = useCallback(() => {
    setError(null);
    setSuccess(null);
  }, []);

  const value = {
    loading,
    error,
    success,
    showLoading,
    hideLoading,
    showError,
    showSuccess,
    clearMessages,
  };

  return <AppContext.Provider value={value}>{children}</AppContext.Provider>;
}

// Custom hook to use the app context
export function useApp() {
  const context = useContext(AppContext);
  if (!context) {
    throw new Error('useApp must be used within AppProvider');
  }
  return context;
}

export default AppContext;
