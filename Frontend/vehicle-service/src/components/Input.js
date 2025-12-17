// Input Component - Reusable form input
export default function Input({ 
  label, 
  name, 
  type = 'text', 
  value, 
  onChange, 
  error, 
  required = false,
  placeholder = '',
  className = '',
  ...props 
}) {
  return (
    <div className={`mb-5 ${className}`}>
      {label && (
        <label htmlFor={name} className="block text-base font-bold text-slate-800 mb-2">
          {label} {required && <span className="text-red-600 font-extrabold text-lg">*</span>}
        </label>
      )}
      <input
        id={name}
        name={name}
        type={type}
        value={value}
        onChange={onChange}
        placeholder={placeholder}
        required={required}
        className={`w-full px-4 py-3 text-base font-medium text-slate-900 border-2 rounded-lg focus:outline-none focus:ring-3 focus:ring-blue-600 focus:border-blue-600 shadow-sm placeholder:text-slate-500 placeholder:font-normal ${
          error ? 'border-red-500' : 'border-slate-300'
        }`}
        {...props}
      />
      {error && <p className="mt-2 text-sm font-semibold text-red-700">{error}</p>}
    </div>
  );
}
