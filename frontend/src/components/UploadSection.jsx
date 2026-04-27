import { useState } from 'react'

export default function UploadSection({ onUpload }) {
  const [file, setFile] = useState(null)

  return (
    <div className="rounded-xl bg-slate-900 p-4 border border-slate-700">
      <h2 className="text-xl font-semibold text-white">Upload Contract</h2>
      <input
        className="mt-3 block w-full text-sm text-slate-200"
        type="file"
        accept=".pdf,.docx,.txt"
        onChange={(e) => setFile(e.target.files?.[0])}
      />
      <button
        className="mt-3 rounded bg-indigo-500 px-4 py-2 text-white"
        onClick={() => file && onUpload(file)}
      >
        Upload
      </button>
    </div>
  )
}
