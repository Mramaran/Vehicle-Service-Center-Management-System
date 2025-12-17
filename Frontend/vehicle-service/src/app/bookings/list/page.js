// Booking List Page
'use client';

import { useState, useEffect } from 'react';
import { useRouter } from 'next/navigation';
import Card from '@/components/Card';
import Table from '@/components/Table';
import Button from '@/components/Button';
import LoadingSpinner from '@/components/LoadingSpinner';
import Alert from '@/components/Alert';
import bookingService from '@/services/bookingService';

export default function BookingList() {
  const router = useRouter();
  const [bookings, setBookings] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [success, setSuccess] = useState(null);
  const [statusFilter, setStatusFilter] = useState('');

  useEffect(() => {
    fetchBookings();
  }, []);

  const fetchBookings = async () => {
    try {
      setLoading(true);
      const data = await bookingService.getAll(1, 100);
      setBookings(data);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  const handleFilterByStatus = async (status) => {
    if (!status) {
      fetchBookings();
      return;
    }

    try {
      setLoading(true);
      const data = await bookingService.getByStatus(status);
      setBookings(data);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  const handleStatusChange = async (booking, newStatus) => {
    try {
      await bookingService.updateStatus(booking.id, newStatus);
      setSuccess('Booking status updated successfully');
      fetchBookings();
    } catch (err) {
      setError(err.message);
    }
  };

  const handleDelete = async (booking) => {
    if (!confirm('Are you sure you want to delete this booking?')) {
      return;
    }

    try {
      await bookingService.delete(booking.id);
      setSuccess('Booking deleted successfully');
      fetchBookings();
    } catch (err) {
      setError(err.message);
    }
  };

  const columns = [
    { key: 'id', label: 'ID' },
    { key: 'vehicle_id', label: 'Vehicle ID' },
    { key: 'service_type', label: 'Service Type' },
    { key: 'booking_date', label: 'Booking Date' },
    { key: 'scheduled_date', label: 'Scheduled Date' },
    {
      key: 'status',
      label: 'Status',
      render: (value, row) => (
        <select
          value={value}
          onChange={(e) => handleStatusChange(row, e.target.value)}
          className="border rounded px-2 py-1"
        >
          <option value="Pending">Pending</option>
          <option value="In Progress">In Progress</option>
          <option value="Completed">Completed</option>
          <option value="Cancelled">Cancelled</option>
        </select>
      ),
    },
    {
      key: 'estimated_cost',
      label: 'Estimated Cost',
      render: (value) => value ? `$${value}` : 'N/A',
    },
  ];

  if (loading) {
    return <LoadingSpinner fullScreen />;
  }

  return (
    <div className="space-y-6">
      <div className="flex justify-between items-center">
        <h1 className="text-3xl font-bold text-gray-900">Booking Management</h1>
        <Button onClick={() => router.push('/bookings/create')}>
          Create New Booking
        </Button>
      </div>

      {error && <Alert type="error" message={error} onClose={() => setError(null)} />}
      {success && <Alert type="success" message={success} onClose={() => setSuccess(null)} />}

      <Card>
        <div className="flex gap-4 mb-6">
          <select
            value={statusFilter}
            onChange={(e) => {
              setStatusFilter(e.target.value);
              handleFilterByStatus(e.target.value);
            }}
            className="px-3 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
          >
            <option value="">All Statuses</option>
            <option value="Pending">Pending</option>
            <option value="In Progress">In Progress</option>
            <option value="Completed">Completed</option>
            <option value="Cancelled">Cancelled</option>
          </select>
          <Button variant="secondary" onClick={fetchBookings}>
            Clear Filter
          </Button>
        </div>

        <Table
          columns={columns}
          data={bookings}
          onDelete={handleDelete}
        />
      </Card>
    </div>
  );
}
