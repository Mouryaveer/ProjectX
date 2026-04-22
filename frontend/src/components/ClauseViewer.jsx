export default function ClauseViewer({ clauses = [] }) {
  const color = (risk) =>
    risk === 'High' ? 'border-red-500' : risk === 'Medium' ? 'border-yellow-500' : 'border-green-500'

  return (
    <div className="rounded-xl bg-slate-900 p-4 border border-slate-700">
      <h2 className="text-xl font-semibold text-white mb-2">Clause Viewer</h2>
      <div className="max-h-[360px] overflow-y-auto space-y-2">
        {clauses.map((clause) => (
          <div key={`${clause.section_index}-${clause.text.slice(0, 12)}`} className={`border-l-4 ${color(clause.risk_level)} bg-slate-800 p-3`}>
            <p className="text-xs text-slate-400">Section {clause.section_index} · {clause.risk_level}</p>
            <p className="text-slate-200">{clause.text}</p>
          </div>
        ))}
      </div>
    </div>
  )
}
