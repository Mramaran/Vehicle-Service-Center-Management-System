// Dashboard Page - Main overview page
'use client';

import { useState, useEffect } from 'react';
import Card from '@/components/Card';
import LoadingSpinner from '@/components/LoadingSpinner';
import Button from '@/components/Button';
import Link from 'next/link';
import customerService from '@/services/customerService';
import bookingService from '@/services/bookingService';
import vehicleService from '@/services/vehicleService';

export default function Dashboard() {
  const [loading, setLoading] = useState(true);
  const [stats, setStats] = useState({
    totalCustomers: 0,
    totalVehicles: 0,
    pendingBookings: 0,
    upcomingBookings: 0,
  });
  const [upcomingBookings, setUpcomingBookings] = useState([]);

  useEffect(() => {
    fetchDashboardData();
  }, []);

  const fetchDashboardData = async () => {
    try {
      setLoading(true);
      
      // Fetch stats
      const [customers, vehicles, pending, upcoming] = await Promise.all([
        customerService.getAll(1, 100),
        vehicleService.getAll(1, 100),
        bookingService.getByStatus('Pending'),
        bookingService.getUpcoming(),
      ]);

      setStats({
        totalCustomers: customers.length,
        totalVehicles: vehicles.length,
        pendingBookings: pending.length,
        upcomingBookings: upcoming.length,
      });

      setUpcomingBookings(upcoming.slice(0, 5)); // Show only first 5
    } catch (error) {
      console.error('Error fetching dashboard data:', error);
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return <LoadingSpinner fullScreen />;
  }

  return (
    <div className="space-y-6">
      <div className="flex justify-between items-center">
        <h1 className="text-3xl font-bold text-gray-900">Dashboard</h1>
        <div className="space-x-2">
          <Link href="/customers/add">
            <Button>Add Customer</Button>
          </Link>
          <Link href="/bookings/create">
            <Button variant="success">New Booking</Button>
          </Link>
        </div>
      </div>

      {/* Statistics Cards */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
        <Card>
          <div className="text-center">
            <p className="text-gray-600 text-sm">Total Customers</p>
            <p className="text-4xl font-bold text-blue-600 mt-2">{stats.totalCustomers}</p>
          </div>
        </Card>
        <Card>
          <div className="text-center">
            <p className="text-gray-600 text-sm">Total Vehicles</p>
            <p className="text-4xl font-bold text-green-600 mt-2">{stats.totalVehicles}</p>
          </div>
        </Card>
        <Card>
          <div className="text-center">
            <p className="text-gray-600 text-sm">Pending Bookings</p>
            <p className="text-4xl font-bold text-yellow-600 mt-2">{stats.pendingBookings}</p>
          </div>
        </Card>
        <Card>
          <div className="text-center">
            <p className="text-gray-600 text-sm">Upcoming Bookings</p>
            <p className="text-4xl font-bold text-purple-600 mt-2">{stats.upcomingBookings}</p>
          </div>
        </Card>
      </div>

      {/* Upcoming Bookings */}
      <Card title="Upcoming Bookings (Next 7 Days)">
        {upcomingBookings.length === 0 ? (
          <p className="text-gray-500 text-center py-4">No upcoming bookings</p>
        ) : (
          <div className="space-y-3">
            {upcomingBookings.map((booking) => (
              <div
                key={booking.id}
                className="flex justify-between items-center p-4 bg-gray-50 rounded-lg"
              >
                <div>
                  <p className="font-semibold">Vehicle ID: {booking.vehicle_id}</p>
                  <p className="text-sm text-gray-600">
                    {booking.service_type} - {booking.scheduled_date}
                  </p>
                </div>
                <span
                  className={`px-3 py-1 rounded-full text-sm font-medium ${
                    booking.status === 'Pending'
                      ? 'bg-yellow-100 text-yellow-800'
                      : booking.status === 'In Progress'
                      ? 'bg-blue-100 text-blue-800'
                      : 'bg-green-100 text-green-800'
                  }`}
                >
                  {booking.status}
                </span>
              </div>
            ))}
          </div>
        )}
        <div className="mt-4 text-center">
          <Link href="/bookings/list">
            <Button variant="outline">View All Bookings</Button>
          </Link>
        </div>
      </Card>

      {/* Quick Links */}
      <Card title="Quick Links">
        <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
          <Link href="/customers/list" className="p-4 bg-blue-50 rounded-lg text-center hover:bg-blue-100 transition">
            <p className="font-semibold text-blue-700">Customer List</p>
          </Link>
          <Link href="/vehicles/list" className="p-4 bg-green-50 rounded-lg text-center hover:bg-green-100 transition">
            <p className="font-semibold text-green-700">Vehicle List</p>
          </Link>
          <Link href="/bookings/calendar" className="p-4 bg-purple-50 rounded-lg text-center hover:bg-purple-100 transition">
            <p className="font-semibold text-purple-700">Booking Calendar</p>
          </Link>
          <Link href="/reports" className="p-4 bg-orange-50 rounded-lg text-center hover:bg-orange-100 transition">
            <p className="font-semibold text-orange-700">Reports</p>
          </Link>
        </div>
      </Card>
    </div>
  );
}
