import { Bar } from 'react-chartjs-2'
import { Chart as ChartJS, BarElement, CategoryScale, LinearScale, Tooltip, Legend } from 'chart.js'

ChartJS.register(BarElement, CategoryScale, LinearScale, Tooltip, Legend)

export default function RiskDashboard({ clauses = [] }) {
  const counts = {
    High: clauses.filter((c) => c.risk_level === 'High').length,
    Medium: clauses.filter((c) => c.risk_level === 'Medium').length,
    Low: clauses.filter((c) => c.risk_level === 'Low').length,
  }

  return (
    <div className="rounded-xl bg-slate-900 p-4 border border-slate-700">
      <h2 className="text-xl font-semibold text-white mb-2">Risk Dashboard</h2>
      <Bar
        data={{
          labels: ['High', 'Medium', 'Low'],
          datasets: [{ label: 'Clauses', data: [counts.High, counts.Medium, counts.Low] }],
        }}
      />
    </div>
  )
}
