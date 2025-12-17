// Vehicle List Page
'use client';

import { useState, useEffect } from 'react';
import { useRouter } from 'next/navigation';
import Card from '@/components/Card';
import Table from '@/components/Table';
import Button from '@/components/Button';
import Input from '@/components/Input';
import LoadingSpinner from '@/components/LoadingSpinner';
import Alert from '@/components/Alert';
import vehicleService from '@/services/vehicleService';

export default function VehicleList() {
  const router = useRouter();
  const [vehicles, setVehicles] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [success, setSuccess] = useState(null);
  const [filters, setFilters] = useState({
    make: '',
    model: '',
    year: '',
  });

  useEffect(() => {
    fetchVehicles();
  }, []);

  const fetchVehicles = async () => {
    try {
      setLoading(true);
      const data = await vehicleService.getAll(1, 100);
      setVehicles(data);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  const handleFilter = async () => {
    const activeFilters = {};
    if (filters.make) activeFilters.make = filters.make;
    if (filters.model) activeFilters.model = filters.model;
    if (filters.year) activeFilters.year = parseInt(filters.year);

    if (Object.keys(activeFilters).length === 0) {
      fetchVehicles();
      return;
    }

    try {
      setLoading(true);
      const data = await vehicleService.filter(activeFilters);
      setVehicles(data);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  const handleDelete = async (vehicle) => {
    if (!confirm(`Are you sure you want to delete this vehicle (${vehicle.license_plate})?`)) {
      return;
    }

    try {
      await vehicleService.delete(vehicle.id);
      setSuccess('Vehicle deleted successfully');
      fetchVehicles();
    } catch (err) {
      setError(err.message);
    }
  };

  const columns = [
    { key: 'id', label: 'ID' },
    { key: 'customer_id', label: 'Customer ID' },
    { key: 'make', label: 'Make' },
    { key: 'model', label: 'Model' },
    { key: 'year', label: 'Year' },
    { key: 'license_plate', label: 'License Plate' },
    { key: 'mileage', label: 'Mileage' },
  ];

  if (loading) {
    return <LoadingSpinner fullScreen />;
  }

  return (
    <div className="space-y-6">
      <div className="flex justify-between items-center">
        <h1 className="text-3xl font-bold text-gray-900">Vehicle Management</h1>
        <Button onClick={() => router.push('/vehicles/add')}>
          Add New Vehicle
        </Button>
      </div>

      {error && <Alert type="error" message={error} onClose={() => setError(null)} />}
      {success && <Alert type="success" message={success} onClose={() => setSuccess(null)} />}

      <Card>
        <div className="grid grid-cols-1 md:grid-cols-4 gap-4 mb-6">
          <Input
            placeholder="Make"
            value={filters.make}
            onChange={(e) => setFilters((prev) => ({ ...prev, make: e.target.value }))}
          />
          <Input
            placeholder="Model"
            value={filters.model}
            onChange={(e) => setFilters((prev) => ({ ...prev, model: e.target.value }))}
          />
          <Input
            placeholder="Year"
            type="number"
            value={filters.year}
            onChange={(e) => setFilters((prev) => ({ ...prev, year: e.target.value }))}
          />
          <div className="flex gap-2">
            <Button onClick={handleFilter}>Filter</Button>
            <Button variant="secondary" onClick={() => {
              setFilters({ make: '', model: '', year: '' });
              fetchVehicles();
            }}>
              Clear
            </Button>
          </div>
        </div>

        <Table
          columns={columns}
          data={vehicles}
          onDelete={handleDelete}
        />
      </Card>
    </div>
  );
}
