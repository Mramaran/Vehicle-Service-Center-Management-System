// Create Booking Page
'use client';

import { useState, useEffect } from 'react';
import { useRouter } from 'next/navigation';
import Card from '@/components/Card';
import Input from '@/components/Input';
import Button from '@/components/Button';
import LoadingSpinner from '@/components/LoadingSpinner';
import Alert from '@/components/Alert';
import bookingService from '@/services/bookingService';
import vehicleService from '@/services/vehicleService';

export default function CreateBooking() {
  const router = useRouter();
  const [vehicles, setVehicles] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [formData, setFormData] = useState({
    vehicle_id: '',
    service_type: 'Routine',
    booking_date: new Date().toISOString().split('T')[0],
    scheduled_date: '',
    completion_date: '',
    estimated_cost: '',
    actual_cost: '',
    notes: '',
    status: 'Pending',
  });

  useEffect(() => {
    fetchVehicles();
  }, []);

  const fetchVehicles = async () => {
    try {
      const data = await vehicleService.getAll(1, 1000);
      setVehicles(data);
    } catch (err) {
      setError('Failed to load vehicles: ' + err.message);
    }
  };

  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData((prev) => ({ ...prev, [name]: value }));
  };

  const validateForm = () => {
    if (!formData.vehicle_id) {
      setError('Please select a vehicle');
      return false;
    }

    if (!formData.scheduled_date) {
      setError('Scheduled date is required');
      return false;
    }

    // Validate scheduled date is not before booking date
    if (new Date(formData.scheduled_date) < new Date(formData.booking_date)) {
      setError('Scheduled date cannot be before booking date');
      return false;
    }

    // Validate completion date is not before scheduled date
    if (formData.completion_date && new Date(formData.completion_date) < new Date(formData.scheduled_date)) {
      setError('Completion date cannot be before scheduled date');
      return false;
    }

    // Validate costs are positive
    if (formData.estimated_cost && parseFloat(formData.estimated_cost) <= 0) {
      setError('Estimated cost must be positive');
      return false;
    }

    if (formData.actual_cost && parseFloat(formData.actual_cost) <= 0) {
      setError('Actual cost must be positive');
      return false;
    }

    // Validate notes length
    if (formData.notes && formData.notes.length > 1000) {
      setError('Notes cannot exceed 1000 characters');
      return false;
    }

    return true;
  };

  const handleSubmit = async (e) => {
    e.preventDefault();

    if (!validateForm()) {
      return;
    }

    try {
      setLoading(true);
      setError(null);

      // Prepare data - only send non-empty values
      const dataToSend = {
        vehicle_id: parseInt(formData.vehicle_id),
        service_type: formData.service_type,
        booking_date: formData.booking_date,
        scheduled_date: formData.scheduled_date,
        status: formData.status,
      };

      if (formData.completion_date) {
        dataToSend.completion_date = formData.completion_date;
      }

      if (formData.estimated_cost) {
        dataToSend.estimated_cost = parseFloat(formData.estimated_cost);
      }

      if (formData.actual_cost) {
        dataToSend.actual_cost = parseFloat(formData.actual_cost);
      }

      if (formData.notes.trim()) {
        dataToSend.notes = formData.notes.trim();
      }

      await bookingService.create(dataToSend);
      router.push('/bookings/list');
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return <LoadingSpinner fullScreen />;
  }

  return (
    <div className="max-w-2xl mx-auto">
      <h1 className="text-3xl font-bold text-gray-900 mb-6">Create New Booking</h1>

      {error && <Alert type="error" message={error} onClose={() => setError(null)} />}

      <Card>
        <form onSubmit={handleSubmit} className="space-y-4">
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">
              Vehicle *
            </label>
            <select
              name="vehicle_id"
              value={formData.vehicle_id}
              onChange={handleChange}
              required
              className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
            >
              <option value="">Select a vehicle</option>
              {vehicles.map((vehicle) => (
                <option key={vehicle.id} value={vehicle.id}>
                  {vehicle.make} {vehicle.model} ({vehicle.license_plate})
                </option>
              ))}
            </select>
          </div>

          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">
              Service Type *
            </label>
            <select
              name="service_type"
              value={formData.service_type}
              onChange={handleChange}
              required
              className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
            >
              <option value="Routine">Routine</option>
              <option value="Repair">Repair</option>
              <option value="Accident">Accident</option>
              <option value="Custom">Custom</option>
            </select>
          </div>

          <Input
            label="Booking Date *"
            type="date"
            name="booking_date"
            value={formData.booking_date}
            onChange={handleChange}
            required
          />

          <Input
            label="Scheduled Date *"
            type="date"
            name="scheduled_date"
            value={formData.scheduled_date}
            onChange={handleChange}
            required
          />

          <Input
            label="Completion Date (Optional)"
            type="date"
            name="completion_date"
            value={formData.completion_date}
            onChange={handleChange}
          />

          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">
              Status *
            </label>
            <select
              name="status"
              value={formData.status}
              onChange={handleChange}
              required
              className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
            >
              <option value="Pending">Pending</option>
              <option value="In Progress">In Progress</option>
              <option value="Completed">Completed</option>
              <option value="Cancelled">Cancelled</option>
            </select>
          </div>

          <Input
            label="Estimated Cost (Optional)"
            type="number"
            name="estimated_cost"
            value={formData.estimated_cost}
            onChange={handleChange}
            step="0.01"
            min="0"
          />

          <Input
            label="Actual Cost (Optional)"
            type="number"
            name="actual_cost"
            value={formData.actual_cost}
            onChange={handleChange}
            step="0.01"
            min="0"
          />

          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">
              Notes (Optional, max 1000 characters)
            </label>
            <textarea
              name="notes"
              value={formData.notes}
              onChange={handleChange}
              maxLength={1000}
              rows={4}
              className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
            />
            <p className="text-sm text-gray-500 mt-1">
              {formData.notes.length}/1000 characters
            </p>
          </div>

          <div className="flex gap-4 pt-4">
            <Button type="submit" disabled={loading}>
              {loading ? 'Creating...' : 'Create Booking'}
            </Button>
            <Button
              type="button"
              variant="secondary"
              onClick={() => router.push('/bookings/list')}
            >
              Cancel
            </Button>
          </div>
        </form>
      </Card>
    </div>
  );
}
