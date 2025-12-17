// Customer API Service - All customer-related API calls
import api from '@/lib/api';

const customerService = {
  // Get all customers with pagination
  getAll: async (page = 1, limit = 10) => {
    const response = await api.get('/customers', {
      params: { page, limit }
    });
    return response.data;
  },

  // Get customer by ID
  getById: async (id) => {
    const response = await api.get(`/customers/${id}`);
    return response.data;
  },

  // Create new customer
  create: async (customerData) => {
    const response = await api.post('/customers', customerData);
    return response.data;
  },

  // Update customer
  update: async (id, customerData) => {
    const response = await api.put(`/customers/${id}`, customerData);
    return response.data;
  },

  // Delete customer
  delete: async (id) => {
    const response = await api.delete(`/customers/${id}`);
    return response.data;
  },

  // Search customers
  search: async (searchTerm) => {
    const response = await api.get('/customers/search', {
      params: { search: searchTerm }
    });
    return response.data;
  },
};

export default customerService;
