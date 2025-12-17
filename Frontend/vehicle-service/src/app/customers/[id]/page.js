// Customer Details Page
'use client';

import { useState, useEffect } from 'react';
import { useRouter } from 'next/navigation';
import Card from '@/components/Card';
import Button from '@/components/Button';
import Table from '@/components/Table';
import LoadingSpinner from '@/components/LoadingSpinner';
import Alert from '@/components/Alert';
import customerService from '@/services/customerService';
import vehicleService from '@/services/vehicleService';

export default function CustomerDetails({ params }) {
  const router = useRouter();
  const [customer, setCustomer] = useState(null);
  const [vehicles, setVehicles] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    fetchCustomerData();
  }, [params.id]);

  const fetchCustomerData = async () => {
    try {
      setLoading(true);
      const [customerData, vehiclesData] = await Promise.all([
        customerService.getById(params.id),
        vehicleService.getByCustomer(params.id),
      ]);
      setCustomer(customerData);
      setVehicles(vehiclesData);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return <LoadingSpinner fullScreen />;
  }

  if (error || !customer) {
    return (
      <div className="space-y-6">
        <Alert type="error" message={error || 'Customer not found'} />
        <Button onClick={() => router.push('/customers/list')}>Back to List</Button>
      </div>
    );
  }

  const vehicleColumns = [
    { key: 'make', label: 'Make' },
    { key: 'model', label: 'Model' },
    { key: 'year', label: 'Year' },
    { key: 'license_plate', label: 'License Plate' },
    { key: 'mileage', label: 'Mileage' },
  ];

  return (
    <div className="space-y-6">
      <div className="flex justify-between items-center">
        <h1 className="text-3xl font-bold text-gray-900">Customer Details</h1>
        <div className="space-x-2">
          <Button variant="secondary" onClick={() => router.push('/customers/list')}>
            Back to List
          </Button>
        </div>
      </div>

      <Card title="Customer Information">
        <div className="grid grid-cols-2 gap-4">
          <div>
            <p className="text-sm text-gray-600">Name</p>
            <p className="font-semibold">{customer.name}</p>
          </div>
          <div>
            <p className="text-sm text-gray-600">Email</p>
            <p className="font-semibold">{customer.email}</p>
          </div>
          <div>
            <p className="text-sm text-gray-600">Phone</p>
            <p className="font-semibold">{customer.phone}</p>
          </div>
          <div>
            <p className="text-sm text-gray-600">Address</p>
            <p className="font-semibold">{customer.address || 'N/A'}</p>
          </div>
        </div>
      </Card>

      <Card title="Vehicles">
        <div className="mb-4">
          <Button onClick={() => router.push(`/vehicles/add?customerId=${customer.id}`)}>
            Add New Vehicle
          </Button>
        </div>
        {vehicles.length === 0 ? (
          <p className="text-gray-500 text-center py-4">No vehicles registered</p>
        ) : (
          <Table columns={vehicleColumns} data={vehicles} />
        )}
      </Card>
    </div>
  );
}
