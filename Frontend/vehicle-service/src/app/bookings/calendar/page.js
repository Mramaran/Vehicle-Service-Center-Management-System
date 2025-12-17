// Booking Calendar Page
'use client';

import { useState, useEffect } from 'react';
import { useRouter } from 'next/navigation';
import Card from '@/components/Card';
import Button from '@/components/Button';
import LoadingSpinner from '@/components/LoadingSpinner';
import Alert from '@/components/Alert';
import bookingService from '@/services/bookingService';

export default function BookingCalendar() {
  const router = useRouter();
  const [bookings, setBookings] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [currentDate, setCurrentDate] = useState(new Date());
  const [selectedDate, setSelectedDate] = useState(null);

  useEffect(() => {
    fetchBookings();
  }, [currentDate]);

  const fetchBookings = async () => {
    try {
      setLoading(true);
      const data = await bookingService.getAll(1, 1000);
      setBookings(data);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  const getStatusColor = (status) => {
    switch (status) {
      case 'Pending':
        return 'bg-yellow-100 border-yellow-400 text-yellow-800';
      case 'In Progress':
        return 'bg-blue-100 border-blue-400 text-blue-800';
      case 'Completed':
        return 'bg-green-100 border-green-400 text-green-800';
      case 'Cancelled':
        return 'bg-red-100 border-red-400 text-red-800';
      default:
        return 'bg-gray-100 border-gray-400 text-gray-800';
    }
  };

  const getDaysInMonth = (date) => {
    return new Date(date.getFullYear(), date.getMonth() + 1, 0).getDate();
  };

  const getFirstDayOfMonth = (date) => {
    return new Date(date.getFullYear(), date.getMonth(), 1).getDay();
  };

  const getBookingsForDate = (date) => {
    const dateStr = date.toISOString().split('T')[0];
    return bookings.filter(
      (booking) =>
        booking.scheduled_date === dateStr ||
        booking.booking_date === dateStr ||
        booking.completion_date === dateStr
    );
  };

  const previousMonth = () => {
    setCurrentDate(new Date(currentDate.getFullYear(), currentDate.getMonth() - 1, 1));
  };

  const nextMonth = () => {
    setCurrentDate(new Date(currentDate.getFullYear(), currentDate.getMonth() + 1, 1));
  };

  const renderCalendar = () => {
    const daysInMonth = getDaysInMonth(currentDate);
    const firstDay = getFirstDayOfMonth(currentDate);
    const days = [];

    // Add empty cells for days before the first day of the month
    for (let i = 0; i < firstDay; i++) {
      days.push(<div key={`empty-${i}`} className="h-24 border border-gray-200"></div>);
    }

    // Add cells for each day of the month
    for (let day = 1; day <= daysInMonth; day++) {
      const date = new Date(currentDate.getFullYear(), currentDate.getMonth(), day);
      const dayBookings = getBookingsForDate(date);
      const isToday =
        date.toDateString() === new Date().toDateString();

      days.push(
        <div
          key={day}
          className={`h-24 border border-gray-200 p-1 overflow-y-auto cursor-pointer hover:bg-gray-50 ${
            isToday ? 'bg-blue-50' : ''
          }`}
          onClick={() => setSelectedDate(date)}
        >
          <div className={`text-sm font-medium ${isToday ? 'text-blue-600' : 'text-gray-700'}`}>
            {day}
          </div>
          <div className="space-y-1 mt-1">
            {dayBookings.map((booking) => (
              <div
                key={booking.id}
                className={`text-xs p-1 rounded border ${getStatusColor(booking.status)}`}
                title={`${booking.service_type} - ${booking.status}`}
              >
                {booking.service_type.slice(0, 3)}
              </div>
            ))}
          </div>
        </div>
      );
    }

    return days;
  };

  const renderSelectedDateBookings = () => {
    if (!selectedDate) return null;

    const dayBookings = getBookingsForDate(selectedDate);

    return (
      <Card className="mt-6">
        <h3 className="text-lg font-semibold mb-4">
          Bookings for {selectedDate.toLocaleDateString('en-US', {
            weekday: 'long',
            year: 'numeric',
            month: 'long',
            day: 'numeric',
          })}
        </h3>
        {dayBookings.length === 0 ? (
          <p className="text-gray-500">No bookings for this date</p>
        ) : (
          <div className="space-y-3">
            {dayBookings.map((booking) => (
              <div
                key={booking.id}
                className={`p-3 rounded border ${getStatusColor(booking.status)}`}
              >
                <div className="flex justify-between items-start">
                  <div>
                    <p className="font-medium">
                      Vehicle ID: {booking.vehicle_id} - {booking.service_type}
                    </p>
                    <p className="text-sm">Status: {booking.status}</p>
                    <p className="text-sm">
                      Scheduled: {booking.scheduled_date}
                    </p>
                    {booking.estimated_cost && (
                      <p className="text-sm">Cost: ${booking.estimated_cost}</p>
                    )}
                  </div>
                  <Button
                    variant="secondary"
                    onClick={() => router.push(`/bookings/${booking.id}`)}
                  >
                    View
                  </Button>
                </div>
              </div>
            ))}
          </div>
        )}
      </Card>
    );
  };

  if (loading) {
    return <LoadingSpinner fullScreen />;
  }

  return (
    <div className="space-y-6">
      <div className="flex justify-between items-center">
        <h1 className="text-3xl font-bold text-gray-900">Booking Calendar</h1>
        <Button onClick={() => router.push('/bookings/create')}>
          Create New Booking
        </Button>
      </div>

      {error && <Alert type="error" message={error} onClose={() => setError(null)} />}

      <Card>
        <div className="flex justify-between items-center mb-6">
          <Button variant="secondary" onClick={previousMonth}>
            Previous
          </Button>
          <h2 className="text-xl font-semibold">
            {currentDate.toLocaleDateString('en-US', {
              month: 'long',
              year: 'numeric',
            })}
          </h2>
          <Button variant="secondary" onClick={nextMonth}>
            Next
          </Button>
        </div>

        <div className="grid grid-cols-7 gap-0">
          {['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'].map((day) => (
            <div
              key={day}
              className="text-center font-semibold text-gray-700 py-2 border border-gray-200 bg-gray-100"
            >
              {day}
            </div>
          ))}
          {renderCalendar()}
        </div>

        <div className="mt-6 flex gap-6">
          <div className="flex items-center gap-2">
            <div className="w-4 h-4 bg-yellow-100 border border-yellow-400 rounded"></div>
            <span className="text-sm">Pending</span>
          </div>
          <div className="flex items-center gap-2">
            <div className="w-4 h-4 bg-blue-100 border border-blue-400 rounded"></div>
            <span className="text-sm">In Progress</span>
          </div>
          <div className="flex items-center gap-2">
            <div className="w-4 h-4 bg-green-100 border border-green-400 rounded"></div>
            <span className="text-sm">Completed</span>
          </div>
          <div className="flex items-center gap-2">
            <div className="w-4 h-4 bg-red-100 border border-red-400 rounded"></div>
            <span className="text-sm">Cancelled</span>
          </div>
        </div>
      </Card>

      {renderSelectedDateBookings()}
    </div>
  );
}
