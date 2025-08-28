import axios from 'axios';

const API_BASE_URL = process.env.REACT_APP_API_URL || '/api';

export const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const setAuthToken = (token) => {
  if (token) {
    api.defaults.headers.common['Authorization'] = `Bearer ${token}`;
  } else {
    delete api.defaults.headers.common['Authorization'];
  }
};

export const courseService = {
  getCourses: (params) => api.get('/courses', { params }),
  getCourse: (id) => api.get(`/courses/${id}`),
  getTrending: () => api.get('/courses/trending'),
  getRecommendations: (persona) => api.get(`/courses/recommendations/${persona}`),
  completeCourse: (id, data) => api.post(`/courses/${id}/complete`, data),
  getComments: (id) => api.get(`/courses/${id}/comments`),
};

export const voteService = {
  castVote: (data) => api.post('/votes', data),
  removeVote: (id) => api.delete(`/votes/${id}`),
  getMyVotes: () => api.get('/votes/my-votes'),
  getLeaderboard: () => api.get('/votes/leaderboard'),
};

export const commentService = {
  addComment: (data) => api.post('/comments', data),
  editComment: (id, data) => api.put(`/comments/${id}`, data),
  deleteComment: (id) => api.delete(`/comments/${id}`),
  highlightComment: (id, highlight) => api.post(`/comments/${id}/highlight`, { highlight }),
};

export const requestService = {
  getRequests: (params) => api.get('/requests', { params }),
  submitRequest: (data) => api.post('/requests', data),
  updateStatus: (id, status) => api.put(`/requests/${id}/status`, { status }),
  getTopRequests: () => api.get('/requests/top'),
};

export const userService = {
  getUsers: () => api.get('/users'),
  getUser: (id) => api.get(`/users/${id}`),
  updateUser: (id, data) => api.put(`/users/${id}`, data),
  getUserCompletions: (id) => api.get(`/users/${id}/completed-courses`),
  resetVotes: (id) => api.post(`/users/${id}/reset-votes`),
};

export const adminService = {
  getStats: () => api.get('/admin/stats'),
  getEngagementReport: () => api.get('/admin/reports/engagement'),
  getGapsAnalysis: () => api.get('/admin/reports/gaps'),
  seedData: () => api.post('/admin/seed-data'),
  exportUsers: () => api.get('/admin/export/users', { responseType: 'blob' }),
  exportCourses: () => api.get('/admin/export/courses', { responseType: 'blob' }),
};