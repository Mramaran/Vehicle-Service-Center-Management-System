// Card Component - Reusable card container
export default function Card({ children, title, className = '' }) {
  return (
    <div className={`bg-white rounded-xl shadow-lg border-2 border-slate-200 p-8 hover:shadow-xl transition-shadow duration-200 ${className}`}>
      {title && <h3 className="text-2xl font-bold mb-5 text-slate-900">{title}</h3>}
      {children}
    </div>
  );
}
