// Vehicle API Service - All vehicle-related API calls
import api from '@/lib/api';

const vehicleService = {
  // Get all vehicles with pagination
  getAll: async (page = 1, limit = 10) => {
    const response = await api.get('/vehicles', {
      params: { page, limit }
    });
    return response.data;
  },

  // Get vehicle by ID
  getById: async (id) => {
    const response = await api.get(`/vehicles/${id}`);
    return response.data;
  },

  // Get vehicles by customer ID
  getByCustomer: async (customerId) => {
    const response = await api.get(`/vehicles/customer/${customerId}`);
    return response.data;
  },

  // Create new vehicle
  create: async (vehicleData) => {
    const response = await api.post('/vehicles', vehicleData);
    return response.data;
  },

  // Update vehicle
  update: async (id, vehicleData) => {
    const response = await api.put(`/vehicles/${id}`, vehicleData);
    return response.data;
  },

  // Delete vehicle
  delete: async (id) => {
    const response = await api.delete(`/vehicles/${id}`);
    return response.data;
  },

  // Filter vehicles
  filter: async (filters) => {
    const response = await api.get('/vehicles/filter', {
      params: filters // { make, model, year }
    });
    return response.data;
  },
};

export default vehicleService;
