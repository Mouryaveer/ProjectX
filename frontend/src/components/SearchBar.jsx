import { useState } from 'react'

export default function SearchBar({ onSearch }) {
  const [query, setQuery] = useState('payment')
  return (
    <div className="rounded-xl bg-slate-900 p-4 border border-slate-700">
      <h2 className="text-xl font-semibold text-white">Smart Search</h2>
      <div className="mt-2 flex gap-2">
        <input
          className="w-full rounded bg-slate-800 text-slate-200 px-3 py-2"
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          placeholder="payment, termination, penalty"
        />
        <button className="rounded bg-indigo-500 px-4 py-2 text-white" onClick={() => onSearch(query)}>
          Search
        </button>
      </div>
    </div>
  )
}
