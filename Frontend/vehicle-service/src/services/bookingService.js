// Booking API Service - All booking-related API calls
import api from '@/lib/api';

const bookingService = {
  // Get all bookings with pagination
  getAll: async (page = 1, limit = 10) => {
    const response = await api.get('/bookings', {
      params: { page, limit }
    });
    return response.data;
  },

  // Get booking by ID
  getById: async (id) => {
    const response = await api.get(`/bookings/${id}`);
    return response.data;
  },

  // Get bookings by status
  getByStatus: async (status) => {
    const response = await api.get(`/bookings/status/${status}`);
    return response.data;
  },

  // Get bookings by date
  getByDate: async (date) => {
    const response = await api.get(`/bookings/date/${date}`);
    return response.data;
  },

  // Get upcoming bookings (next 7 days)
  getUpcoming: async () => {
    const response = await api.get('/bookings/upcoming');
    return response.data;
  },

  // Create new booking
  create: async (bookingData) => {
    const response = await api.post('/bookings', bookingData);
    return response.data;
  },

  // Update booking
  update: async (id, bookingData) => {
    const response = await api.put(`/bookings/${id}`, bookingData);
    return response.data;
  },

  // Update booking status
  updateStatus: async (id, status) => {
    const response = await api.put(`/bookings/${id}/status`, { status });
    return response.data;
  },

  // Delete booking
  delete: async (id) => {
    const response = await api.delete(`/bookings/${id}`);
    return response.data;
  },

  // Search bookings
  search: async (filters) => {
    const response = await api.get('/bookings/search', {
      params: filters // { vehicle_id }
    });
    return response.data;
  },
};

export default bookingService;
