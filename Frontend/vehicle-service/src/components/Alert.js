// Alert Component - Display success/error messages
'use client';

import { useEffect } from 'react';

export default function Alert({ type = 'info', message, onClose, autoClose = true }) {
  useEffect(() => {
    if (autoClose && onClose) {
      const timer = setTimeout(onClose, 5000);
      return () => clearTimeout(timer);
    }
  }, [autoClose, onClose]);

  const styles = {
    success: 'bg-green-100 border-green-500 text-green-900 font-semibold shadow-md',
    error: 'bg-red-100 border-red-500 text-red-900 font-semibold shadow-md',
    warning: 'bg-amber-100 border-amber-500 text-amber-900 font-semibold shadow-md',
    info: 'bg-blue-100 border-blue-500 text-blue-900 font-semibold shadow-md',
  };

  return (
    <div className={`border-l-4 p-5 rounded-lg ${styles[type]} flex justify-between items-center text-base`}>
      <span className="font-bold">{message}</span>
      {onClose && (
        <button onClick={onClose} className="ml-4 text-2xl font-extrabold hover:opacity-70">
          ×
        </button>
      )}
    </div>
  );
}
