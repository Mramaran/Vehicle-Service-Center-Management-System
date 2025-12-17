// Navigation Component
'use client';

import Link from 'next/link';
import { usePathname } from 'next/navigation';

export default function Navigation() {
  const pathname = usePathname();

  const navItems = [
    { href: '/dashboard', label: '📊 Dashboard', icon: '📊' },
    { href: '/customers/list', label: '👥 Customers', icon: '👥' },
    { href: '/vehicles/list', label: '🚗 Vehicles', icon: '🚗' },
    { href: '/bookings/list', label: '📋 Bookings', icon: '📋' },
    { href: '/bookings/calendar', label: '📅 Calendar', icon: '📅' },
    { href: '/reports', label: '📈 Reports', icon: '📈' },
  ];

  return (
    <nav className="bg-gradient-to-r from-blue-900 to-slate-800 text-white shadow-2xl border-b-4 border-amber-500">
      <div className="container mx-auto px-4">
        <div className="flex items-center justify-between h-20">
          <Link href="/dashboard" className="text-3xl font-extrabold tracking-tight hover:text-amber-400 transition-colors duration-200">
            🚗 Vehicle Service Center
          </Link>
          <div className="flex space-x-2">
            {navItems.map((item) => (
              <Link
                key={item.href}
                href={item.href}
                className={`px-4 py-2 rounded-lg text-base font-bold hover:bg-blue-700 hover:text-amber-400 transition-all duration-200 ${
                  pathname.startsWith(item.href) ? 'bg-blue-700 text-amber-400 shadow-lg' : ''
                }`}
              >
                {item.label}
              </Link>
            ))}
          </div>
        </div>
      </div>
    </nav>
  );
}
