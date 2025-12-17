// Table Component - Reusable data table
export default function Table({ columns, data, onEdit, onDelete, onView }) {
  if (!data || data.length === 0) {
    return (
      <div className="text-center py-12 text-slate-600 text-lg font-semibold">
        No data available
      </div>
    );
  }

  return (
    <div className="overflow-x-auto rounded-xl border-2 border-slate-300 shadow-lg">
      <table className="min-w-full bg-white">
        <thead className="bg-gradient-to-r from-slate-700 to-slate-800">
          <tr>
            {columns.map((column) => (
              <th
                key={column.key}
                className="px-6 py-4 text-left text-sm font-extrabold text-white uppercase tracking-wide"
              >
                {column.label}
              </th>
            ))}
            {(onEdit || onDelete || onView) && (
              <th className="px-6 py-4 text-left text-sm font-extrabold text-white uppercase tracking-wide">
                Actions
              </th>
            )}
          </tr>
        </thead>
        <tbody className="divide-y-2 divide-slate-200">
          {data.map((row, rowIndex) => (
            <tr key={rowIndex} className="hover:bg-blue-50 transition-colors duration-150">
              {columns.map((column) => (
                <td key={column.key} className="px-6 py-4 whitespace-nowrap text-base font-semibold text-slate-900">
                  {column.render ? column.render(row[column.key], row) : row[column.key]}
                </td>
              ))}
              {(onEdit || onDelete || onView) && (
                <td className="px-6 py-4 whitespace-nowrap text-sm space-x-2">
                  {onView && (
                    <button
                      onClick={() => onView(row)}
                      className="text-blue-700 hover:text-blue-900 font-bold hover:underline"
                    >
                      View
                    </button>
                  )}
                  {onEdit && (
                    <button
                      onClick={() => onEdit(row)}
                      className="text-green-700 hover:text-green-900 font-bold hover:underline"
                    >
                      Edit
                    </button>
                  )}
                  {onDelete && (
                    <button
                      onClick={() => onDelete(row)}
                      className="text-red-700 hover:text-red-900 font-bold hover:underline"
                    >
                      Delete
                    </button>
                  )}
                </td>
              )}
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
