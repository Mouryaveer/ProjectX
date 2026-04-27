import { useState } from 'react'

const defaultTemplate = 'Payment terms and termination clause must include liability constraints.'

export default function ComparisonView({ onCompare, compareResult }) {
  const [templateText, setTemplateText] = useState(defaultTemplate)

  return (
    <div className="rounded-xl bg-slate-900 p-4 border border-slate-700">
      <h2 className="text-xl font-semibold text-white">Document Comparison</h2>
      <textarea
        className="w-full mt-2 min-h-[100px] rounded bg-slate-800 text-slate-200 p-2"
        value={templateText}
        onChange={(e) => setTemplateText(e.target.value)}
      />
      <button className="mt-2 rounded bg-indigo-500 px-4 py-2 text-white" onClick={() => onCompare(templateText)}>
        Compare
      </button>
      {compareResult && (
        <div className="mt-3 text-slate-200 text-sm">
          <p>Similarity: {(compareResult.similarity_ratio * 100).toFixed(1)}%</p>
          <p>LCS Length: {compareResult.lcs_length}</p>
          <p>Missing terms: {compareResult.missing_terms.join(', ') || 'None'}</p>
        </div>
      )}
    </div>
  )
}
