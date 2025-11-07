import axios from 'axios'

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:5000/api'

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
})

// Add auth token to requests
api.interceptors.request.use((config) => {
  const token = localStorage.getItem('access_token')
  if (token) {
    config.headers.Authorization = `Bearer ${token}`
  }
  return config
})

// Handle auth errors
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      localStorage.removeItem('access_token')
      window.location.href = '/login'
    }
    return Promise.reject(error)
  }
)

// Auth endpoints
export const authAPI = {
  login: (email, password) => api.post('/auth/login', { email, password }),
  register: (email, password, name) => api.post('/auth/register', { email, password, name }),
  getCurrentUser: () => api.get('/auth/me'),
}

// Projects endpoints
export const projectsAPI = {
  getAll: () => api.get('/projects'),
  getById: (id) => api.get(`/projects/${id}`),
  create: (data) => api.post('/projects', data),
  update: (id, data) => api.put(`/projects/${id}`, data),
  delete: (id) => api.delete(`/projects/${id}`),
}

// Tasks endpoints
export const tasksAPI = {
  getByProject: (projectId) => api.get(`/projects/${projectId}/tasks`),
  create: (projectId, data) => api.post(`/projects/${projectId}/tasks`, data),
  update: (id, data) => api.put(`/tasks/${id}`, data),
  delete: (id) => api.delete(`/tasks/${id}`),
}

// Expenses endpoints
export const expensesAPI = {
  getByProject: (projectId) => api.get(`/projects/${projectId}/expenses`),
  create: (projectId, data) => api.post(`/projects/${projectId}/expenses`, data),
  update: (id, data) => api.put(`/expenses/${id}`, data),
  delete: (id) => api.delete(`/expenses/${id}`),
  getSummary: () => api.get('/expenses/summary'),
}

// Budgets endpoints
export const budgetsAPI = {
  getByProject: (projectId) => api.get(`/projects/${projectId}/budgets`),
  create: (projectId, data) => api.post(`/projects/${projectId}/budgets`, data),
  update: (id, data) => api.put(`/budgets/${id}`, data),
  delete: (id) => api.delete(`/budgets/${id}`),
}

// Calculators endpoints
export const calculatorsAPI = {
  calculateVAT: (amount, vatRate) => api.post('/calculators/vat', { amount, vat_rate: vatRate }),
  calculateLandFees: (landPrice) => api.post('/calculators/land-fees', { land_price: landPrice }),
  calculatePermitFees: (areaM2, zoneType) => api.post('/calculators/permit-fees', { construction_area_m2: areaM2, zone_type: zoneType }),
  calculateMortgage: (principal, annualRate, years) => api.post('/calculators/mortgage', { principal, annual_rate: annualRate, years }),
  calculateAffordability: (monthlyIncome, debtRatio) => api.post('/calculators/mortgage-affordability', { monthly_income: monthlyIncome, debt_ratio: debtRatio }),
  calculateROI: (initialInvestment, annualReturn, years, appreciation) => api.post('/calculators/roi', {
    initial_investment: initialInvestment,
    annual_return: annualReturn,
    years,
    property_value_appreciation: appreciation
  }),
  estimateConstruction: (areaM2, qualityLevel) => api.post('/calculators/construction-estimate', { area_m2: areaM2, quality_level: qualityLevel }),
}

export default api
