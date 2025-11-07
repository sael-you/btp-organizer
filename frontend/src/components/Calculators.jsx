import { useState } from 'react'
import { calculatorsAPI } from '../services/api'

export default function Calculators() {
  const [activeCalculator, setActiveCalculator] = useState('mortgage')
  const [results, setResults] = useState(null)

  const calculators = [
    { name: 'Mortgage', key: 'mortgage' },
    { name: 'ROI', key: 'roi' },
    { name: 'Land Fees', key: 'land' },
    { name: 'Construction Estimate', key: 'construction' },
  ]

  return (
    <div className="px-4 sm:px-0">
      <h1 className="text-3xl font-bold text-gray-900 mb-6">Calculators</h1>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* Calculator Selection */}
        <div className="lg:col-span-1">
          <div className="bg-white shadow rounded-lg p-4">
            <h2 className="text-lg font-medium text-gray-900 mb-4">Select Calculator</h2>
            <nav className="space-y-2">
              {calculators.map((calc) => (
                <button
                  key={calc.key}
                  onClick={() => {
                    setActiveCalculator(calc.key)
                    setResults(null)
                  }}
                  className={`w-full text-left px-4 py-2 rounded-md ${
                    activeCalculator === calc.key
                      ? 'bg-primary-100 text-primary-700'
                      : 'text-gray-700 hover:bg-gray-100'
                  }`}
                >
                  {calc.name}
                </button>
              ))}
            </nav>
          </div>
        </div>

        {/* Calculator Form */}
        <div className="lg:col-span-2">
          <div className="bg-white shadow rounded-lg p-6">
            {activeCalculator === 'mortgage' && <MortgageCalculator setResults={setResults} />}
            {activeCalculator === 'roi' && <ROICalculator setResults={setResults} />}
            {activeCalculator === 'land' && <LandFeesCalculator setResults={setResults} />}
            {activeCalculator === 'construction' && <ConstructionEstimateCalculator setResults={setResults} />}

            {/* Results */}
            {results && (
              <div className="mt-6 pt-6 border-t border-gray-200">
                <h3 className="text-lg font-medium text-gray-900 mb-4">Results</h3>
                <pre className="bg-gray-50 p-4 rounded-md overflow-x-auto text-sm">
                  {JSON.stringify(results, null, 2)}
                </pre>
              </div>
            )}
          </div>
        </div>
      </div>
    </div>
  )
}

function MortgageCalculator({ setResults }) {
  const [form, setForm] = useState({ principal: '', annual_rate: '', years: '' })

  const handleSubmit = async (e) => {
    e.preventDefault()
    try {
      const response = await calculatorsAPI.calculateMortgage(
        parseFloat(form.principal),
        parseFloat(form.annual_rate),
        parseInt(form.years)
      )
      setResults(response.data)
    } catch (error) {
      console.error('Error:', error)
    }
  }

  return (
    <form onSubmit={handleSubmit} className="space-y-4">
      <h2 className="text-lg font-medium text-gray-900">Mortgage Calculator</h2>
      <div>
        <label className="block text-sm font-medium text-gray-700">Loan Amount (MAD)</label>
        <input
          type="number"
          required
          value={form.principal}
          onChange={(e) => setForm({ ...form, principal: e.target.value })}
          className="mt-1 block w-full px-3 py-2 border border-gray-300 rounded-md"
        />
      </div>
      <div>
        <label className="block text-sm font-medium text-gray-700">Annual Interest Rate (e.g., 0.05 for 5%)</label>
        <input
          type="number"
          step="0.001"
          required
          value={form.annual_rate}
          onChange={(e) => setForm({ ...form, annual_rate: e.target.value })}
          className="mt-1 block w-full px-3 py-2 border border-gray-300 rounded-md"
        />
      </div>
      <div>
        <label className="block text-sm font-medium text-gray-700">Loan Duration (Years)</label>
        <input
          type="number"
          required
          value={form.years}
          onChange={(e) => setForm({ ...form, years: e.target.value })}
          className="mt-1 block w-full px-3 py-2 border border-gray-300 rounded-md"
        />
      </div>
      <button
        type="submit"
        className="w-full px-4 py-2 bg-primary-600 text-white rounded-md hover:bg-primary-700"
      >
        Calculate
      </button>
    </form>
  )
}

function ROICalculator({ setResults }) {
  const [form, setForm] = useState({
    initial_investment: '',
    annual_return: '',
    years: '',
    appreciation: '0.03',
  })

  const handleSubmit = async (e) => {
    e.preventDefault()
    try {
      const response = await calculatorsAPI.calculateROI(
        parseFloat(form.initial_investment),
        parseFloat(form.annual_return),
        parseInt(form.years),
        parseFloat(form.appreciation)
      )
      setResults(response.data)
    } catch (error) {
      console.error('Error:', error)
    }
  }

  return (
    <form onSubmit={handleSubmit} className="space-y-4">
      <h2 className="text-lg font-medium text-gray-900">ROI Calculator</h2>
      <div>
        <label className="block text-sm font-medium text-gray-700">Initial Investment (MAD)</label>
        <input
          type="number"
          required
          value={form.initial_investment}
          onChange={(e) => setForm({ ...form, initial_investment: e.target.value })}
          className="mt-1 block w-full px-3 py-2 border border-gray-300 rounded-md"
        />
      </div>
      <div>
        <label className="block text-sm font-medium text-gray-700">Annual Rental Return (MAD)</label>
        <input
          type="number"
          required
          value={form.annual_return}
          onChange={(e) => setForm({ ...form, annual_return: e.target.value })}
          className="mt-1 block w-full px-3 py-2 border border-gray-300 rounded-md"
        />
      </div>
      <div>
        <label className="block text-sm font-medium text-gray-700">Investment Period (Years)</label>
        <input
          type="number"
          required
          value={form.years}
          onChange={(e) => setForm({ ...form, years: e.target.value })}
          className="mt-1 block w-full px-3 py-2 border border-gray-300 rounded-md"
        />
      </div>
      <div>
        <label className="block text-sm font-medium text-gray-700">Property Appreciation Rate (e.g., 0.03 for 3%)</label>
        <input
          type="number"
          step="0.001"
          required
          value={form.appreciation}
          onChange={(e) => setForm({ ...form, appreciation: e.target.value })}
          className="mt-1 block w-full px-3 py-2 border border-gray-300 rounded-md"
        />
      </div>
      <button
        type="submit"
        className="w-full px-4 py-2 bg-primary-600 text-white rounded-md hover:bg-primary-700"
      >
        Calculate
      </button>
    </form>
  )
}

function LandFeesCalculator({ setResults }) {
  const [landPrice, setLandPrice] = useState('')

  const handleSubmit = async (e) => {
    e.preventDefault()
    try {
      const response = await calculatorsAPI.calculateLandFees(parseFloat(landPrice))
      setResults(response.data)
    } catch (error) {
      console.error('Error:', error)
    }
  }

  return (
    <form onSubmit={handleSubmit} className="space-y-4">
      <h2 className="text-lg font-medium text-gray-900">Land Acquisition Fees Calculator</h2>
      <div>
        <label className="block text-sm font-medium text-gray-700">Land Purchase Price (MAD)</label>
        <input
          type="number"
          required
          value={landPrice}
          onChange={(e) => setLandPrice(e.target.value)}
          className="mt-1 block w-full px-3 py-2 border border-gray-300 rounded-md"
        />
      </div>
      <button
        type="submit"
        className="w-full px-4 py-2 bg-primary-600 text-white rounded-md hover:bg-primary-700"
      >
        Calculate
      </button>
    </form>
  )
}

function ConstructionEstimateCalculator({ setResults }) {
  const [form, setForm] = useState({ area_m2: '', quality_level: 'medium' })

  const handleSubmit = async (e) => {
    e.preventDefault()
    try {
      const response = await calculatorsAPI.estimateConstruction(
        parseFloat(form.area_m2),
        form.quality_level
      )
      setResults(response.data)
    } catch (error) {
      console.error('Error:', error)
    }
  }

  return (
    <form onSubmit={handleSubmit} className="space-y-4">
      <h2 className="text-lg font-medium text-gray-900">Construction Cost Estimator</h2>
      <div>
        <label className="block text-sm font-medium text-gray-700">Construction Area (m²)</label>
        <input
          type="number"
          required
          value={form.area_m2}
          onChange={(e) => setForm({ ...form, area_m2: e.target.value })}
          className="mt-1 block w-full px-3 py-2 border border-gray-300 rounded-md"
        />
      </div>
      <div>
        <label className="block text-sm font-medium text-gray-700">Quality Level</label>
        <select
          value={form.quality_level}
          onChange={(e) => setForm({ ...form, quality_level: e.target.value })}
          className="mt-1 block w-full px-3 py-2 border border-gray-300 rounded-md"
        >
          <option value="basic">Basic</option>
          <option value="medium">Medium</option>
          <option value="high">High</option>
          <option value="luxury">Luxury</option>
        </select>
      </div>
      <button
        type="submit"
        className="w-full px-4 py-2 bg-primary-600 text-white rounded-md hover:bg-primary-700"
      >
        Calculate
      </button>
    </form>
  )
}
