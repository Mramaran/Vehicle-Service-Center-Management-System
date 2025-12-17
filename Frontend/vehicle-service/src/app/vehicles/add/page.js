// Add Vehicle Page
'use client';

import { useState, useEffect } from 'react';
import { useRouter, useSearchParams } from 'next/navigation';
import Card from '@/components/Card';
import Input from '@/components/Input';
import Button from '@/components/Button';
import Alert from '@/components/Alert';
import LoadingSpinner from '@/components/LoadingSpinner';
import vehicleService from '@/services/vehicleService';
import customerService from '@/services/customerService';

export default function AddVehicle() {
  const router = useRouter();
  const searchParams = useSearchParams();
  const [loading, setLoading] = useState(false);
  const [loadingCustomers, setLoadingCustomers] = useState(true);
  const [error, setError] = useState(null);
  const [customers, setCustomers] = useState([]);
  const [formData, setFormData] = useState({
    customer_id: searchParams.get('customerId') || '',
    make: '',
    model: '',
    year: new Date().getFullYear(),
    license_plate: '',
    mileage: '',
    last_service_date: '',
  });
  const [errors, setErrors] = useState({});

  useEffect(() => {
    fetchCustomers();
  }, []);

  const fetchCustomers = async () => {
    try {
      const data = await customerService.getAll(1, 100);
      setCustomers(data);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoadingCustomers(false);
    }
  };

  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData((prev) => ({ ...prev, [name]: value }));
    if (errors[name]) {
      setErrors((prev) => ({ ...prev, [name]: '' }));
    }
  };

  const validate = () => {
    const newErrors = {};

    if (!formData.customer_id) {
      newErrors.customer_id = 'Customer is required';
    }

    if (!formData.make.trim()) {
      newErrors.make = 'Make is required';
    }

    if (!formData.model.trim()) {
      newErrors.model = 'Model is required';
    }

    if (!formData.year || formData.year < 1886 || formData.year > new Date().getFullYear() + 1) {
      newErrors.year = 'Please enter a valid year';
    }

    if (!formData.license_plate.trim()) {
      newErrors.license_plate = 'License plate is required';
    }

    setErrors(newErrors);
    return Object.keys(newErrors).length === 0;
  };

  const handleSubmit = async (e) => {
    e.preventDefault();

    if (!validate()) {
      return;
    }

    try {
      setLoading(true);
      setError(null);
      
      const submitData = {
        ...formData,
        customer_id: parseInt(formData.customer_id),
        year: parseInt(formData.year),
        mileage: formData.mileage ? parseInt(formData.mileage) : null,
        last_service_date: formData.last_service_date || null,
      };

      await vehicleService.create(submitData);
      router.push('/vehicles/list');
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  if (loadingCustomers) {
    return <LoadingSpinner fullScreen />;
  }

  return (
    <div className="max-w-2xl mx-auto space-y-6">
      <h1 className="text-3xl font-bold text-gray-900">Add New Vehicle</h1>

      {error && <Alert type="error" message={error} onClose={() => setError(null)} />}

      <Card>
        <form onSubmit={handleSubmit} className="space-y-4">
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">
              Customer <span className="text-red-500">*</span>
            </label>
            <select
              name="customer_id"
              value={formData.customer_id}
              onChange={handleChange}
              className={`w-full px-3 py-2 border rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500 ${
                errors.customer_id ? 'border-red-500' : 'border-gray-300'
              }`}
              required
            >
              <option value="">Select a customer</option>
              {customers.map((customer) => (
                <option key={customer.id} value={customer.id}>
                  {customer.name} - {customer.email}
                </option>
              ))}
            </select>
            {errors.customer_id && <p className="mt-1 text-sm text-red-500">{errors.customer_id}</p>}
          </div>

          <Input
            label="Make"
            name="make"
            value={formData.make}
            onChange={handleChange}
            error={errors.make}
            required
            placeholder="e.g., Toyota"
          />

          <Input
            label="Model"
            name="model"
            value={formData.model}
            onChange={handleChange}
            error={errors.model}
            required
            placeholder="e.g., Camry"
          />

          <Input
            label="Year"
            name="year"
            type="number"
            value={formData.year}
            onChange={handleChange}
            error={errors.year}
            required
          />

          <Input
            label="License Plate"
            name="license_plate"
            value={formData.license_plate}
            onChange={handleChange}
            error={errors.license_plate}
            required
            placeholder="e.g., ABC1234"
          />

          <Input
            label="Mileage"
            name="mileage"
            type="number"
            value={formData.mileage}
            onChange={handleChange}
            error={errors.mileage}
            placeholder="Enter current mileage (optional)"
          />

          <Input
            label="Last Service Date"
            name="last_service_date"
            type="date"
            value={formData.last_service_date}
            onChange={handleChange}
            error={errors.last_service_date}
          />

          <div className="flex gap-4 pt-4">
            <Button type="submit" disabled={loading}>
              {loading ? 'Creating...' : 'Create Vehicle'}
            </Button>
            <Button
              type="button"
              variant="secondary"
              onClick={() => router.push('/vehicles/list')}
            >
              Cancel
            </Button>
          </div>
        </form>
      </Card>
    </div>
  );
}
