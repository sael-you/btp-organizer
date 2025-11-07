import { useEffect, useState } from 'react'
import { Link } from 'react-router-dom'
import { projectsAPI, expensesAPI } from '../services/api'

export default function Dashboard() {
  const [projects, setProjects] = useState([])
  const [summary, setSummary] = useState(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    loadData()
  }, [])

  const loadData = async () => {
    try {
      const [projectsRes, summaryRes] = await Promise.all([
        projectsAPI.getAll(),
        expensesAPI.getSummary(),
      ])
      setProjects(projectsRes.data)
      setSummary(summaryRes.data)
    } catch (error) {
      console.error('Error loading dashboard data:', error)
    } finally {
      setLoading(false)
    }
  }

  if (loading) {
    return <div className="text-center py-12">Loading...</div>
  }

  const activeProjects = projects.filter((p) => p.status === 'in_progress')
  const totalBudget = projects.reduce((sum, p) => sum + p.total_budget, 0)
  const totalExpenses = summary?.total_expenses || 0

  return (
    <div className="px-4 sm:px-0">
      <h1 className="text-3xl font-bold text-gray-900 mb-8">Dashboard</h1>

      {/* Stats */}
      <div className="grid grid-cols-1 gap-5 sm:grid-cols-2 lg:grid-cols-4 mb-8">
        <div className="bg-white overflow-hidden shadow rounded-lg">
          <div className="px-4 py-5 sm:p-6">
            <dt className="text-sm font-medium text-gray-500 truncate">Total Projects</dt>
            <dd className="mt-1 text-3xl font-semibold text-gray-900">{projects.length}</dd>
          </div>
        </div>
        <div className="bg-white overflow-hidden shadow rounded-lg">
          <div className="px-4 py-5 sm:p-6">
            <dt className="text-sm font-medium text-gray-500 truncate">Active Projects</dt>
            <dd className="mt-1 text-3xl font-semibold text-gray-900">{activeProjects.length}</dd>
          </div>
        </div>
        <div className="bg-white overflow-hidden shadow rounded-lg">
          <div className="px-4 py-5 sm:p-6">
            <dt className="text-sm font-medium text-gray-500 truncate">Total Budget</dt>
            <dd className="mt-1 text-3xl font-semibold text-gray-900">
              {totalBudget.toLocaleString()} MAD
            </dd>
          </div>
        </div>
        <div className="bg-white overflow-hidden shadow rounded-lg">
          <div className="px-4 py-5 sm:p-6">
            <dt className="text-sm font-medium text-gray-500 truncate">Total Expenses</dt>
            <dd className="mt-1 text-3xl font-semibold text-gray-900">
              {totalExpenses.toLocaleString()} MAD
            </dd>
          </div>
        </div>
      </div>

      {/* Recent Projects */}
      <div className="bg-white shadow rounded-lg">
        <div className="px-4 py-5 sm:p-6">
          <div className="flex items-center justify-between mb-4">
            <h2 className="text-lg font-medium text-gray-900">Recent Projects</h2>
            <Link
              to="/projects"
              className="text-sm font-medium text-primary-600 hover:text-primary-500"
            >
              View all
            </Link>
          </div>
          {projects.length === 0 ? (
            <div className="text-center py-12">
              <p className="text-gray-500">No projects yet</p>
              <Link
                to="/projects"
                className="mt-4 inline-flex items-center px-4 py-2 border border-transparent shadow-sm text-sm font-medium rounded-md text-white bg-primary-600 hover:bg-primary-700"
              >
                Create your first project
              </Link>
            </div>
          ) : (
            <div className="space-y-4">
              {projects.slice(0, 5).map((project) => (
                <div
                  key={project.id}
                  className="border border-gray-200 rounded-lg p-4 hover:border-primary-300 transition"
                >
                  <div className="flex items-center justify-between">
                    <div>
                      <h3 className="text-sm font-medium text-gray-900">{project.name}</h3>
                      <p className="text-sm text-gray-500">{project.location}</p>
                    </div>
                    <div className="text-right">
                      <span
                        className={`inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium ${
                          project.status === 'in_progress'
                            ? 'bg-green-100 text-green-800'
                            : project.status === 'planning'
                            ? 'bg-blue-100 text-blue-800'
                            : project.status === 'completed'
                            ? 'bg-gray-100 text-gray-800'
                            : 'bg-yellow-100 text-yellow-800'
                        }`}
                      >
                        {project.status.replace('_', ' ')}
                      </span>
                      <p className="mt-1 text-sm text-gray-500">
                        {project.total_budget.toLocaleString()} MAD
                      </p>
                    </div>
                  </div>
                  {project.stats && (
                    <div className="mt-2 flex items-center justify-between text-xs text-gray-500">
                      <span>Budget: {project.stats.budget_utilization.toFixed(1)}%</span>
                      <span>Tasks: {project.stats.completion_rate.toFixed(0)}%</span>
                    </div>
                  )}
                </div>
              ))}
            </div>
          )}
        </div>
      </div>
    </div>
  )
}
