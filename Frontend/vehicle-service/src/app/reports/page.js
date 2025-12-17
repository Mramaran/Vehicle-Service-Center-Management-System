// Reports Page
'use client';

import { useState, useEffect } from 'react';
import Card from '@/components/Card';
import Button from '@/components/Button';
import Input from '@/components/Input';
import LoadingSpinner from '@/components/LoadingSpinner';
import Alert from '@/components/Alert';
import Table from '@/components/Table';
import customerService from '@/services/customerService';
import vehicleService from '@/services/vehicleService';
import bookingService from '@/services/bookingService';

export default function Reports() {
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [success, setSuccess] = useState(null);
  const [reportType, setReportType] = useState('customers');
  const [results, setResults] = useState([]);
  const [filters, setFilters] = useState({
    searchTerm: '',
    startDate: '',
    endDate: '',
    minCost: '',
    maxCost: '',
    status: '',
    serviceType: '',
  });

  const handleFilterChange = (e) => {
    const { name, value } = e.target;
    setFilters((prev) => ({ ...prev, [name]: value }));
  };

  const generateReport = async () => {
    try {
      setLoading(true);
      setError(null);
      let data = [];

      if (reportType === 'customers') {
        if (filters.searchTerm) {
          data = await customerService.search(filters.searchTerm);
        } else {
          data = await customerService.getAll(1, 1000);
        }
      } else if (reportType === 'vehicles') {
        if (filters.searchTerm) {
          data = await vehicleService.filter(filters.searchTerm);
        } else {
          data = await vehicleService.getAll(1, 1000);
        }
      } else if (reportType === 'bookings') {
        data = await bookingService.getAll(1, 1000);

        // Apply filters
        if (filters.status) {
          data = data.filter((b) => b.status === filters.status);
        }

        if (filters.serviceType) {
          data = data.filter((b) => b.service_type === filters.serviceType);
        }

        if (filters.startDate) {
          data = data.filter((b) => b.scheduled_date >= filters.startDate);
        }

        if (filters.endDate) {
          data = data.filter((b) => b.scheduled_date <= filters.endDate);
        }

        if (filters.minCost) {
          data = data.filter(
            (b) => b.estimated_cost && b.estimated_cost >= parseFloat(filters.minCost)
          );
        }

        if (filters.maxCost) {
          data = data.filter(
            (b) => b.estimated_cost && b.estimated_cost <= parseFloat(filters.maxCost)
          );
        }
      }

      setResults(data);
      setSuccess(`Report generated with ${data.length} records`);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  const exportToCSV = () => {
    if (results.length === 0) {
      setError('No data to export');
      return;
    }

    const headers = Object.keys(results[0]).join(',');
    const rows = results.map((row) =>
      Object.values(row)
        .map((value) => {
          // Escape commas and quotes in CSV
          if (typeof value === 'string' && (value.includes(',') || value.includes('"'))) {
            return `"${value.replace(/"/g, '""')}"`;
          }
          return value ?? '';
        })
        .join(',')
    );

    const csv = [headers, ...rows].join('\n');
    const blob = new Blob([csv], { type: 'text/csv' });
    const url = window.URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `${reportType}_report_${new Date().toISOString().split('T')[0]}.csv`;
    a.click();
    window.URL.revokeObjectURL(url);
    setSuccess('Report exported successfully');
  };

  const customerColumns = [
    { key: 'id', label: 'ID' },
    { key: 'name', label: 'Name' },
    { key: 'email', label: 'Email' },
    { key: 'phone', label: 'Phone' },
    { key: 'address', label: 'Address' },
  ];

  const vehicleColumns = [
    { key: 'id', label: 'ID' },
    { key: 'customer_id', label: 'Customer ID' },
    { key: 'make', label: 'Make' },
    { key: 'model', label: 'Model' },
    { key: 'year', label: 'Year' },
    { key: 'license_plate', label: 'License Plate' },
    { key: 'mileage', label: 'Mileage' },
  ];

  const bookingColumns = [
    { key: 'id', label: 'ID' },
    { key: 'vehicle_id', label: 'Vehicle ID' },
    { key: 'service_type', label: 'Service Type' },
    { key: 'booking_date', label: 'Booking Date' },
    { key: 'scheduled_date', label: 'Scheduled Date' },
    { key: 'status', label: 'Status' },
    {
      key: 'estimated_cost',
      label: 'Estimated Cost',
      render: (value) => (value ? `$${value}` : 'N/A'),
    },
  ];

  const getColumns = () => {
    switch (reportType) {
      case 'customers':
        return customerColumns;
      case 'vehicles':
        return vehicleColumns;
      case 'bookings':
        return bookingColumns;
      default:
        return [];
    }
  };

  return (
    <div className="space-y-6">
      <h1 className="text-3xl font-bold text-gray-900">Reports</h1>

      {error && <Alert type="error" message={error} onClose={() => setError(null)} />}
      {success && <Alert type="success" message={success} onClose={() => setSuccess(null)} />}

      <Card>
        <h2 className="text-xl font-semibold mb-4">Generate Report</h2>

        <div className="space-y-4">
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">
              Report Type
            </label>
            <select
              value={reportType}
              onChange={(e) => {
                setReportType(e.target.value);
                setResults([]);
                setFilters({
                  searchTerm: '',
                  startDate: '',
                  endDate: '',
                  minCost: '',
                  maxCost: '',
                  status: '',
                  serviceType: '',
                });
              }}
              className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
            >
              <option value="customers">Customers</option>
              <option value="vehicles">Vehicles</option>
              <option value="bookings">Bookings</option>
            </select>
          </div>

          {(reportType === 'customers' || reportType === 'vehicles') && (
            <Input
              label="Search Term"
              name="searchTerm"
              value={filters.searchTerm}
              onChange={handleFilterChange}
              placeholder="Search..."
            />
          )}

          {reportType === 'bookings' && (
            <>
              <div className="grid grid-cols-2 gap-4">
                <Input
                  label="Start Date"
                  type="date"
                  name="startDate"
                  value={filters.startDate}
                  onChange={handleFilterChange}
                />
                <Input
                  label="End Date"
                  type="date"
                  name="endDate"
                  value={filters.endDate}
                  onChange={handleFilterChange}
                />
              </div>

              <div className="grid grid-cols-2 gap-4">
                <Input
                  label="Min Cost"
                  type="number"
                  name="minCost"
                  value={filters.minCost}
                  onChange={handleFilterChange}
                  step="0.01"
                  min="0"
                />
                <Input
                  label="Max Cost"
                  type="number"
                  name="maxCost"
                  value={filters.maxCost}
                  onChange={handleFilterChange}
                  step="0.01"
                  min="0"
                />
              </div>

              <div className="grid grid-cols-2 gap-4">
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-1">
                    Status
                  </label>
                  <select
                    name="status"
                    value={filters.status}
                    onChange={handleFilterChange}
                    className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
                  >
                    <option value="">All</option>
                    <option value="Pending">Pending</option>
                    <option value="In Progress">In Progress</option>
                    <option value="Completed">Completed</option>
                    <option value="Cancelled">Cancelled</option>
                  </select>
                </div>

                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-1">
                    Service Type
                  </label>
                  <select
                    name="serviceType"
                    value={filters.serviceType}
                    onChange={handleFilterChange}
                    className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
                  >
                    <option value="">All</option>
                    <option value="Routine">Routine</option>
                    <option value="Repair">Repair</option>
                    <option value="Accident">Accident</option>
                    <option value="Custom">Custom</option>
                  </select>
                </div>
              </div>
            </>
          )}

          <div className="flex gap-4 pt-4">
            <Button onClick={generateReport} disabled={loading}>
              {loading ? 'Generating...' : 'Generate Report'}
            </Button>
            {results.length > 0 && (
              <Button variant="success" onClick={exportToCSV}>
                Export to CSV
              </Button>
            )}
          </div>
        </div>
      </Card>

      {loading && <LoadingSpinner />}

      {results.length > 0 && !loading && (
        <Card>
          <h2 className="text-xl font-semibold mb-4">
            Report Results ({results.length} records)
          </h2>
          <Table columns={getColumns()} data={results} />
        </Card>
      )}
    </div>
  );
}
